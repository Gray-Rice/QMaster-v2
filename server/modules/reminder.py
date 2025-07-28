from celery import Celery
import os
import requests
import pandas as pd
from jinja2 import Template
import resend
from dotenv import load_dotenv

load_dotenv()

# from modules.utilities import user_stats

# Initialize Celery
celery = Celery(
    'quiz_notifier',
    broker='redis://localhost:6379/1',
    backend='redis://localhost:6379/1'
)

# Global config
CONFIG = {
    'gchat_webhook': None,
    'resend_api_key': None,
    'email_from': None
}

# --- INIT FUNCTIONS ---
def init_gchat_and_resend(gchat_webhook: str, resend_api_key: str, email_from: str):
    """
    Initialize both services.
    Called from main.py with values from .env
    """
    CONFIG['gchat_webhook'] = gchat_webhook
    CONFIG['resend_api_key'] = resend_api_key
    CONFIG['email_from'] = email_from

    # Initialize Resend
    resend.api_key = resend_api_key
    print("✅ G-Chat and Resend initialized.")

# --- CONTENT GENERATION ---
def generate_daily_content() -> str:
    return """
*QuizBot Daily Reminder* 📣

Hi there! 🌟  
Don’t forget to take today’s quiz — consistency is the key to mastery.

👉 <https://quizsite.example.com|Take Today's Quiz>

Keep up the great work!  
— *QuizBot*
    """.strip()

def generate_monthly_report_content(performance) :
    template_str = """
    <html>
    <body style="font-family: Arial, sans-serif; color: #333; line-height: 1.6;">
        <h2>📅 Monthly Quiz Performance – {{ month }}</h2>
        <p>Hi! Here's how you did this month:</p>
        
        <ul>
            <li><strong>Total Quizzes:</strong> {{ total }}</li>
            <li><strong>Average Score:</strong> {{ "%.1f"|format(avg_score) }}%</li>
        </ul>

        <br>
        <p>
          <a href="https://example.com" 
             style="background-color: #007BFF; color: white; padding: 12px 24px; 
                    text-decoration: none; border-radius: 5px; font-weight: bold;">
             Practice More Quizzes
          </a>
        </p>
        <p><em>— The QuizMaster Team</em></p>
    </body>
    </html>
    """
    template = Template(template_str)
    table_html = df.to_html(index=False, border=0, classes="data", table_id="report")

    subject = f" Your Monthly Quiz Report "
    body = template.render(
        total=performance[1],
        avg_score=performance[2],
    )
    return subject, body

# --- BACKGROUND TASKS ---
@celery.task(bind=True, max_retries=3,name='send_gchat')
def send_gchat_daily_task(self):
    """Send daily reminder via Google Chat."""
    if not CONFIG['gchat_webhook']:
        raise ValueError("G-Chat webhook not initialized.")

    try:
        resp = requests.post(
            CONFIG['gchat_webhook'],
            json={"text": generate_daily_content()},
            timeout=10
        )
        if resp.status_code not in [200, 201]:
            raise Exception(f"Failed: {resp.status_code}, {resp.text}")
        print("✅ Daily reminder sent via G-Chat.")
    except Exception as exc:
        print(f"⚠️ G-Chat send failed: {str(exc)}")
        raise self.retry(exc=exc, countdown=60)

@celery.task(bind=True, max_retries=3)
def send_monthly_report_task(self, performance):
    """Send monthly report via Resend."""
    if not CONFIG['resend_api_key'] or not CONFIG['email_from']:
        raise ValueError("Resend not initialized. Call init_gchat_and_resend().")

    try:

        subject, html_body = generate_monthly_report_content(performance)

        # Send via Resend
        params = {
            "from": f"QuizMaster <{CONFIG['email_from']}>",
            "to": performance[0],
            "subject": subject,
            "html": html_body
        }
        email = resend.Emails.send(params)
        print(f"✅ Monthly report sent to {recipient} | Resend ID: {email['id']}")
    except Exception as exc:
        print(f"⚠️ Resend failed: {str(exc)}")
        raise self.retry(exc=exc, countdown=60)

# --- ON-DEMAND TRIGGER FUNCTIONS ---
def trigger_daily():
    celery.send_task('send_gchat')
    print("📩 Daily reminder task queued.")

def trigger_mail(performance):
    if performance_df.empty:
        raise ValueError("Performance DataFrame is empty.")

    send_monthly_report_task.delay(performance)
    print(f"📩 Monthly report task queued for {recipient_email}.")

init_gchat_and_resend(
        gchat_webhook=os.getenv("GCHAT_WEBHOOK_URL"),
        resend_api_key=os.getenv("RESEND_API_KEY"),
        email_from=os.getenv("EMAIL_FROM")
    )
