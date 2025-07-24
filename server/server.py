from flask import Flask, request, render_template, redirect, url_for, flash, jsonify, session, Response
from flask_restful import Resource, Api
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity, get_jwt
from flask_caching import Cache
from ast import literal_eval

import os, datetime, sys, redis, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Setting Working Directory
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

# custom modules
import modules.dbmanage as dbm
import modules.security as sec
import modules.utilities as util

from modules.utilities import apitools
from modules.caching import *

# Database objects
uobj = dbm.users()
sub = dbm.subject()
chap = dbm.chapter()
quiz = dbm.quiz()
quest = dbm.questions()
sco = dbm.score()


######## START

app = Flask(__name__)
print("Getting Secrets....")
secrets = sec.get_secrets()
if(secrets != None):
    app.config["JWT_SECRET_KEY"] = secrets["SECRET_KEY"]
else:
    print("Secrets Missing Exiting.....")
    exit()

app.config["JWT_ACCESS_TOKEN_EXPIRES"] = datetime.timedelta(hours=24) # increase hours
app.config["JWT_TOKEN_LOCATION"] = ["headers"]
app.config["JWT_HEADER_NAME"] = "Authorization"  # default
app.config["JWT_HEADER_TYPE"] = "Bearer"   

jwt = JWTManager(app)
CORS(app)
api = Api(app)

init_redis(host='localhost', port=6379, db=0)

# JWT Role Extraction code
def jwt_role():
    return get_jwt().get("role") 


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()

    if not username or not password:
        return jsonify({"error": "Username and password required"}), 400

    valid = sec.verify_login(username, password)
    if not valid[0]:
        if valid[1] == "usr":
            return jsonify({"error": "Username does not exist"}), 404
        else:
            return jsonify({"error": "Wrong password"}), 401
    else:
        role = dbm.get_role(username)
        atok = create_access_token(
            identity=username,
            additional_claims={"role": role}
        )
        return jsonify({
            "message": "Login successful",
            "token": atok
        }), 200


@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    username = data.get("username", "").strip()
    password = data.get("password", "").strip()
    fullname = data.get("fullname", "").strip()
    qualification = data.get("qualification", "").strip()
    dob = data.get("dob", "").strip()

    if not util.valid_mail(username):
        return jsonify({"error": "Invalid email format"}), 400

    if not all([username, password, fullname, qualification, dob]):
        return jsonify({"error": "All fields are required"}), 400

    user_data = [username, password, fullname, qualification, dob]

    if uobj.add(user_data):
        return jsonify({"message": "Registration successful"}), 201
    else:
        return jsonify({"error": f"Username {username} already exists"}), 409

############################################################ Search

@app.route('/search',methods=["POST","GET"])
@jwt_required()  
def search():
    data = request.get_json()  # parses the incoming JSON payload
    query = [data.get("category"), data.get("keyword")]
    role = jwt_role()
    if(role == 'user'):
        return util.search(query)
    elif(role == 'admin'):
        return util.search(query,True)
    else:
        return jsonify({"msg":"Invalid JWT"}), 422

################################################################### API

class subject_api(Resource):
    end_res = "subjects"

    @jwt_required()
    @rate_limit()
    @redis_cache()
    def get(self):
        print(self.endpoint)
        subjects = apitools.get_sub()
        if subjects:
            return {"subjects": subjects}
        return {"error": "No subjects found"}, 404

    @jwt_required()
    def post(self):
        role = jwt_role()
        if role != "admin":
            return {"error": "Unauthorized - Admin only"}, 403
        data = request.get_json()
        if not data:
            return {"error": "Missing JSON body"}, 400

        sub_data = [
            data.get("code", "").strip(),
            data.get("subject", "").strip(),
            data.get("description", "").strip()
        ]

        if not all(sub_data):
            return {"error": "All fields are required"}, 400

        if sub.add(sub_data):
            inval_cache(self.end_res)
            return { "message": f"{sub_data[0]}: \"{sub_data[1]}\" added successfully"}, 201
        else:
            return {"error": f"{sub_data[0]}: \"{sub_data[1]}\" already exists"}, 409

    @jwt_required()
    def put(self):
        role = jwt_role()
        if role != "admin":
            return {"error": "Unauthorized - Admin only"}, 403

        data = request.get_json()
        if not data:
            return {"error": "Missing JSON body"}, 400

        up_data = [
            data.get("subject", "").strip(),
            data.get("description", "").strip(),
            data.get("sub_id", "").strip()
        ]

        if not all(up_data):
            return {"error": "All fields are required"}, 400

        if sub.update(up_data):
            inval_cache(self.end_res)
            return {"message": "Subject updated successfully"}, 200
        else:
            return {"error": "Update failed"}, 400

    @jwt_required()
    def delete(self):
        role = jwt_role()
        if role != "admin":
            return {"error": "Unauthorized - Admin only"}, 403

        data = request.get_json()
        if not data or "sub_id" not in data:
            return {"error": "Missing sub_id"}, 400

        sub_id = data["sub_id"].strip()

        if sub.remove(sub_id):
            inval_cache(self.end_res)
            return {"message": "Subject deleted successfully"}, 200
        else:
            return {"error": "Deletion failed"}, 400


class chapter_api(Resource):
    end_res = "chapters"

    @jwt_required()
    @rate_limit()
    @redis_cache()
    def get(self):
        chapters = apitools.get_chap()
        if chapters:
            return {"chapters": chapters}
        return {"error": "No chapters found"}, 404
    
    @jwt_required()
    def post(self):
        role = jwt_role()
        if role != "admin":
            return {"error": "Unauthorized - Admin only"}, 403
        
        data = request.get_json()
        if not data:
            return {"error": "Missing JSON body"}, 400

        chap_data = [
            data.get("sid", "").strip(),
            data.get("code", "").strip(),
            data.get("chapter", "").strip(),
            data.get("description").strip()
        ]

        if not all(chap_data):
            return {"error": "All fields are required"}, 400

        if chap.add(chap_data):
            inval_cache(self.end_res)
            return { "message": f"{chap_data[0]}: \"{chap_data[1]}\" added successfully"}, 201
        else:
            return {"error": f"{chap_data[0]}: \"{chap_data[1]}\" already exists"}, 409

    @jwt_required()
    def put(self):
        role = jwt_role()
        if role != "admin":
            return {"error": "Unauthorized - Admin only"}, 403

        data = request.get_json()
        if not data:
            return {"error": "Missing JSON body"}, 400

        up_data = [
            data.get("chapter", "").strip(),
            data.get("description", "").strip(),
            data.get("chap_id", "").strip()
        ]

        if not all(up_data):
            return {"error": "All fields are required"}, 400

        if chap.update(up_data):
            inval_cache(self.end_res)
            return {"message": "Chapter updated successfully"}, 200
        else:
            return {"error": "Update failed"}, 400

    @jwt_required()
    def delete(self):
        role = jwt_role()
        if role != "admin":
            return {"error": "Unauthorized - Admin only"}, 403

        data = request.get_json()
        if not data or "chap_id" not in data:
            return {"error": "Missing chap_id"}, 400

        chap_id = data["chap_id"].strip()

        if chap.remove(chap_id):
            inval_cache(self.end_res)
            return {"message": "Subject deleted successfully"}, 200
        else:
            return {"error": "Deletion failed"}, 400
        

class quiz_api(Resource):
    end_res = "quiz"

    @jwt_required()
    @rate_limit()
    @redis_cache()
    def get(self):
        quizzes = apitools.get_quiz()
        if quizzes:
            return {"quizzes": quizzes}
        return {"error": "No quizzes found"}, 404

    @jwt_required()
    def post(self):
        role = jwt_role()
        
        if role != "admin":
            return {"error": "Unauthorized - Admin only"}, 403
        
        data = request.get_json()
        if not data:
            return {"error": "Missing JSON body"}, 400

        quiz_data = [
            data.get("cid", "").strip(),
            data.get("quiz", "").strip(),
            data.get("start", "").strip(),
            data.get("end", "").strip(),
            data.get("dur", ""),
            data.get("description", "").strip()
        ]

        if not all(quiz_data):
            return {"error": "All fields are required"}, 400

        if quiz.add(quiz_data):
            inval_cache(self.end_res)
            return {"message": f"{quiz_data[0]}: \"{quiz_data[1]}\" added successfully"}, 201
        else:
            return {"error": f"{quiz_data[0]}: \"{quiz_data[1]}\" already exists"}, 409

    @jwt_required()
    def put(self):
        role = jwt_role()
        if role != "admin":
            return {"error": "Unauthorized - Admin only"}, 403

        data = request.get_json()
        if not data:
            return {"error": "Missing JSON body"}, 400

        up_data = [
            data.get("quiz", "").strip(),
            data.get("start", "").strip(),
            data.get("end", "").strip(),
            data.get("dur", "").strip(),
            data.get("description", "").strip(),
            data.get("quiz_id", "").strip()
        ]

        if not all(up_data):
            return {"error": "All fields are required"}, 400

        if quiz.update(up_data):
            inval_cache(self.end_res)
            return {"message": "Quiz updated successfully"}, 200
        else:
            return {"error": "Update failed"}, 400

    @jwt_required()
    def delete(self):
        role = jwt_role()
        if role != "admin":
            return {"error": "Unauthorized - Admin only"}, 403

        data = request.get_json()
        if not data or "quiz_id" not in data:
            return {"error": "Missing quiz_id"}, 400

        quiz_id = data["quiz_id"].strip()

        if quiz.remove(quiz_id):
            inval_cache(self.end_res)
            return {"message": "Quiz deleted successfully"}, 200
        else:
            return {"error": "Deletion failed"}, 400


class question_api(Resource):
    end_res = "questions"

    @jwt_required()
    @rate_limit()
    @redis_cache()
    def get(self):
        quest = apitools.get_questions()
        if quest:
            return {"questions": quest}
        return {"error": "No questions found"}, 404
        

    @jwt_required()
    def post(self):
        role = jwt_role()
        
        if role != "admin":
            return {"error": "Unauthorized - Admin only"}, 403

        data = request.get_json()
        if not data:
            return {"error": "Missing JSON body"}, 400

        quiz_id = data.get("quiz_id")
        questions = data.get("questions")

        if not quiz_id or not isinstance(questions, list) or not questions:
            return {"error": "quiz_id and questions are required"}, 400

        qdata = []

        for idx, q in enumerate(questions):
            qstatement = q.get("qstatement", "").strip()
            options = q.get("options", [])
            copt = q.get("copt")

            if not qstatement:
                return {"error": f"Question {idx+1} missing statement"}, 400
            if len(options) < 4:
                return {"error": f"Question {idx+1} must have 4 options (use empty strings for unused)"}, 400
            if not options[0].strip() or not options[1].strip():
                return {"error": f"Question {idx+1} requires at least 2 non-empty options"}, 400
            if copt not in [1, 2, 3, 4]:
                return {"error": f"Question {idx+1} has invalid correct option (must be 1–4)"}, 400

            temp = [
                quiz_id,
                qstatement.capitalize(),
                options[0].strip().capitalize(),
                options[1].strip().capitalize(),
                options[2].strip().capitalize() if options[2] else "",
                options[3].strip().capitalize() if options[3] else "",
                copt
            ]

            qdata.append(temp)

        if quest.add(qdata):
            inval_cache(self.end_res)
            return {"message": "Questions added successfully"}, 200
        else:
            return {"error": f"Failed to add question {idx+1}"}, 500
        


    @jwt_required()
    def put(self):
        role = jwt_role()
        if role != "admin":
            return {"error": "Unauthorized - Admin only"}, 403
        
        data = request.get_json()
        if not data:
            return {"error": "Missing JSON body"}, 400

        quest_id = data.get("quest_id")
        qstatement = data.get("qstatement", "").strip()
        options = data.get("options", [])
        copt = data.get("copt")

        if not all([quest_id, qstatement]) or len(options) < 2 or not isinstance(copt, int):
            return {"error": "Incomplete data"}, 400

        updata = [qstatement, *options[:4], copt, quest_id]

        if quest.update(updata):
            inval_cache(self.end_res)
            return {"message": "Question updated successfully"}, 200
        else:
            return {"error": "Failed to update question"}, 500

    @jwt_required()
    def delete(self):
        role = jwt_role()
        if role != "admin":
            return {"error": "Unauthorized - Admin only"}, 403
        
        data = request.get_json()
        if not data:
            return {"error": "Missing JSON body"}, 400

        quest_id = data.get("quest_id")
        if not quest_id:
            return {"error": "Missing quest_id"}, 400

        if quest.remove(quest_id):
            inval_cache(self.end_res)
            return {"message": "Question deleted successfully"}, 200
        else:
            return {"error": "Failed to delete question"}, 500
       

class user_api(Resource):
    @jwt_required()
    @rate_limit()
    @redis_cache()
    def get(self):
        role = jwt_role()
        if role != "admin":
            return {"error": "Unauthorized - Admin only"}, 403

        users = apitools.get_users()
        if not users:
            return {"error": "No questions found"}, 404
        return {"users": users}, 200



class score_api(Resource):
    def get(self):
        token = request.headers.get("X-API-KEY")
        if (not sec.check_token(token)):
            return {"Error": "Unauthorized - Invalid or No API Key Provided"} ,401
        scores = apitools.get_score()
        if (scores):
            return jsonify({"scores": scores})
        return {"Error": "No scoress found"} ,204
        

api.add_resource(subject_api, "/api/subjects")
api.add_resource(chapter_api, "/api/chapters")
api.add_resource(quiz_api, "/api/quiz")
api.add_resource(question_api, '/api/questions')
api.add_resource(score_api, "/api/scores")
api.add_resource(user_api,"/api/users")


################################################################### Protected Routes

######################################################### Scores
# @app.route('/user/report/<int:report_id>/')
# @jwt_required() 
# def view_report(report_id):
#     at = sco.get_report(report_id)
#     score = at[1]
#     ratio = literal_eval(at[2])
#     report = literal_eval(at[3])
#     time = at[4]
#     return render_template("score/report.html",user=session["user"]["fname"],quiz=quiz.name(at[0]),score=score,ratio=ratio,report=report,time=time)

# @app.route('/user/scores/')
# @jwt_required()
# def view_score():
#     user_id = session["user"]["id"]
#     alist = {}
#     for i in sco.get(user_id):
#         temp = [ i[1],
#             i[2],
#             i[3],
#             literal_eval(i[4])
#         ]
#         key = quiz.name(i[0])
#         if(key not in alist):
#             alist[key] = [temp,]
#         else:
#             alist[key].append(temp)
#     if(alist == []):
#         alist=None
#     return render_template("score/attempts.html",alist=alist,user=session["user"]["fname"])

# @app.route('/score/save/<int:quiz_id>/',methods=['POST'])
# @jwt_required() 
# def store_quiz(quiz_id):
#     user_id = session["user"]["id"]
#     qlist,akey = session["quiz_con"]
#     uans = {}
#     report = {}
#     score = 0
#     unat = 0
#     j=0
#     for i in akey.keys():
#         temp = [ request.form.get(i),akey[i] ]
#         uans[i]  = temp[0]
#         temp.append(uans[i] == akey[i])
#         if(temp[-1]):
#             score += 1
#         report[j+1] = [qlist[j][2]]+ temp
#         j+=1
#         if (uans[i] == None):
#             unat += 1
#     ratio = [len(akey),unat]
#     score_data = [quiz_id ,user_id, str(report),score,str(ratio)]
#     if(sco.add(score_data)):
#         return render_template("score/submit.html",user=session["user"]["fname"],quiz_id=quiz_id,score=score,ratio=ratio,report=report)
#     else:
#         return "Error ocured try again"

# ############################################################ User Path
# @app.route('/user/')
# @jwt_required()  
# def user_dashboard():
#     user = session["user"]
#     q = util.timegate([ list(x) for x in  quiz.get()])
#     q = util.parse_name(q)
#     print(q)
#     return render_template("user/dashboard.html",user=user["fname"],sublist=sub.get(),quizlist=q)

# @app.route('/user/quiz/<int:quiz_id>')
# @jwt_required() 
# def user_quiz(quiz_id):
#     dur = int(quiz.get(quiz_id=quiz_id)[0][5]) * 60 
#     qlist,ans = util.strip_ans(quest.get(quiz_id))
#     session["quiz_con"] = [qlist,ans]
#     return render_template("user/quiz.html",user=session["user"],qlist=qlist,quiz_id=quiz_id,dur=dur)




# ############################################################ Questions

# @app.route('/add/questions/',methods=["GET","POST"])
# @jwt_required()  
# def add_question():
#     if(current_user.role != "admin"):
#         return "Error unauthorised"
#     quest_d = session["quest_d"]
#     if request.method == "POST":
#         quiz_id = quest_d[0]
#         n = quest_d[1]
#         quest_data = []
#         for i in range (0,n):
#             temp = [ quiz_id,request.form.get(f'qstatement_{i}').strip().capitalize()]
#             for j in range(0,4):
#                 temp.append( request.form.get(f'opt{i}_{j}').strip().capitalize() )
#             temp.append( int(request.form.get(f'copt_{i}')) )
#             quest_data.append(temp)
#         if(quest.add(quest_data)):
#             mesg = "Successfully added questions"
#         else:
#             mesg = "Error Try again"
#         flash(mesg,"info")
#         return redirect(url_for("admin_question"))
#     return render_template("forms/quest/add.html",n=quest_d[1])

# @app.route('/edit/question',methods=["POST"])
# @jwt_required()
# def edit_quest():
#     up_data = [ request.form.get('qstatement').strip(),]
#     for j in range(0,4):
#         up_data.append( request.form.get(f'opt{j}').strip() )
#     up_data.extend( [int(request.form.get(f'copt')), session["quest_d"] ] )
#     if(quest.update(up_data)):
#         flash(f"Question updated sucessfully","info")
#     else:
#         flash("Error try again","info")
#     return redirect(url_for("admin_question"))

# @app.route("/delete/question", methods=["POST"])
# @jwt_required()
# def del_quest():
#     quest_id = request.form.get("quest_id")
#     if(quest.remove(quest_id)):
#         flash(f"Question deleted sucessfully","info")
#     else:
#         flash("Error try again","info")
#     return redirect(url_for("admin_question"))

# @app.route("/get/quest",methods=["POST"])
# def get_quest():
#     reqtype = request.form.get("reqtype")
#     if(reqtype == "add"):
#         session["quest_d"] = [
#         request.form.get("quiz_id"),
#         int(request.form.get("n")),
#         ]
#         return redirect(url_for("add_question"))

#     elif(reqtype == "edit-temp"):
#         return render_template("forms/quest/temp_edit.html",questlist=quest.get(request.form.get("quiz_id")))
#     elif(reqtype == "del"):
#         return render_template("forms/quest/delete.html",questlist=quest.get(request.form.get("quiz_id")))
#     elif(reqtype == "edit"):
#         session["quest_d"] = request.form.get("quest_id")
#         return render_template("forms/quest/edit.html")

<<<<<<< HEAD
=======
#### Cache invalidator
@app.route("/inval/<string:end>")
def inval(end):
    inval_cache(end)
    return {"msg":"ok"}

>>>>>>> f0ec47a (Added User Dashboard)

if __name__ == '__main__':
    sec.start_checkup()
    app.run(debug=True)