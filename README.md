# Quiz Master V2 

## Usage
#### 1. Create and activate Virtual env
`python -m venv .venv `<br>

Activate venv according to platform.For example in Linux <br>
`source ./venv/bin/activate` 

#### 2. Installing Dependencies
`pip install -r req.txt`

#### 3. Add .env 
with `GCHAT_WEBHOOK_URL=`, `RESEND_API_KEY=` and `EMAIL_FROM=` variable populated.

#### 4. Run app.py
`python ${PWD}/server/server.py` <br>

## Celery worker and Redis
Change redis url to deployment or use docker to create local deployment and make sure it is running.<br> For Celery worker navigate to server/modules and run: <br>
`celery -A reminder  worker -l info` to start with monitoring.


## Client Building (Optional)
Incase of building frontend again: <br>
Navigate into `client` folder and run `npm install` then proceed to build or run as dev


## Links

[Problem Statement](https://docs.google.com/document/u/1/d/e/2PACX-1vQPKy9dWH4FsUZZrOp8rXF-hJysrtXVz_tQs3GQp12W5Ua9mAqre9bzbzDSygaE_r5jDkuQwdBNkFzu/pub)<br>
[Milestone](https://docs.google.com/document/u/1/d/e/2PACX-1vT3vAilbkk1HVEY54PfXBg4NxCsHfRjOYuEDS5ololuckz_z3u3E5xxGhFqQkwkLXw3j5TmWbDxRqzx/pub)