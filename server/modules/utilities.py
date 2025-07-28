from flask import render_template,jsonify
import modules.dbmanage as dbm
from datetime import datetime
from ast import literal_eval
import re
import pandas as pd

def valid_mail(mail):
    return re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', mail)

class apitools():
    @staticmethod
    def get_users():
        obj = dbm.users()
        out = []
        for i in obj.get():
            temp = {}
            temp["id"] = i[0]
            temp["username"] = i[1]
            temp["fullname"] = i[2]
            temp["qualification"] = i[3]
            temp["dob"] = i[4]
            out.append(temp)
        return out

    @staticmethod
    def get_sub():
        obj = dbm.subject()
        out = []
        for i in obj.get():
            temp = {}
            temp["id"] = i[0]
            temp["code"] = i[1]
            temp["name"] = i[2]
            temp["description"] = i[3]
            out.append(temp)
        return out
    
    @staticmethod
    def get_chap():
        obj = dbm.chapter()
        sub = dbm.subject()
        out = []
        for i in obj.get():
            temp = {}
            temp["id"] = i[0]
            temp["subject"] = subswap(i[1])
            temp["code"] = i[2]
            temp["name"] = i[3]
            temp["description"] = i[4]
            out.append(temp)
        return out
    
    @staticmethod
    def get_quiz():
        obj = dbm.quiz()
        out = []
        for i in obj.get():
            temp = {}
            temp["id"] = i[0]
            temp["chapter"],temp["subject"] = chapswap(i[1])
            temp["name"] = i[2]
            temp["start"] = i[3]
            temp["end"] = i[4]
            temp["dur"] = i[5]
            temp["description"] = i[6]
            temp["val"] = timegate(temp)
            out.append(temp)
        return out

    @staticmethod
    def get_questions():
        obj = dbm.questions()
        quiz = dbm.quiz()
        out = {}

        for i in obj.get():
            res = process_quest(list(i))
            res.extend(quizswap(res[1]))
            if res[5] not in out.keys():
                out[res[5]] = []
            temp = {}
            temp["id"] = res[0]
            temp["qstatement"] = res[2]
            temp["options"] = res[3]
            temp["copt"] = res[4]
            out[res[5]].append(temp)
        return out

    @staticmethod
    def get_score():
        obj = dbm.score()
        out = {}
        for i in obj.get():
            temp = {}
            temp["id"] = i[0]
            temp["name"],temp["chapter"],temp["subject"] = quizswap(i[1])
            temp["time"] = i[3]
            temp["score"] = i[5]
            temp["total"],temp["unattempted"] = literal_eval(i[6])
            temp["incorrect"] = temp["total"] - temp["score"]
            temp["report"] = literal_eval(i[4])
            user = userswap(i[2])
            if(user in out.keys()):
                out[user].append(temp)
            else:
                out[user] = [temp,]
        return out

def get_attempts(user_id):
    obj = dbm.score()
    alist = obj.get(user_id=user_id)
    obj = dbm.quiz()
    out = {}
    for i in alist:
        key = obj.name(i[0])
        if(key not in out.keys()):
            out[key] = []
        temp = {}
        temp["id"] = i[1]
        temp["time"] = i[2]
        temp["marks"] = i[3]
        temp["ratio"] = literal_eval(i[4])

        out[key].append(temp)
    return out



def user_list():
    obj = dbm.users()
    out = []
    for i in obj.get():
        out.append(list(i))
    return out

def user_stats():
    ul = user_list()
    out = []
    for i in ul:
        temp = export_user(i[0])
        total = len(temp)
        avg_score = temp["marks"].mean()
        out.append([i[1],total,avg_score])
    return out
    

def export_user(user_id):
    alist = get_attempts(user_id)
    out = []
    for quiz_name, attempts in alist.items():
        for attempt in attempts:
            row = {
                'quiz_name': quiz_name,
                'time': attempt['time'],
                'marks': attempt['marks'],
                'total_questions': attempt['ratio'][0],
                'unattempted': attempt['ratio'][1],
                'attempted': attempt['ratio'][0] - attempt['ratio'][1]
            }
            out.append(row)
    df = pd.DataFrame(out)
    return df

def qq_list(quiz_id):
    obj = dbm.questions()
    quiz = dbm.quiz()
    out = []

    for i in obj.get(quiz_id):
        res = process_quest(list(i))
        res.extend(quizswap(res[1]))
        temp = {}
        temp["id"] = res[0]
        temp["qstatement"] = res[2]
        temp["options"] = res[3]
        temp["copt"] = res[4]
        out.append(temp)
    print(out)
    return out

def qq_ans(quiz_id):
    obj = dbm.questions()
    quiz = dbm.quiz()
    out = {}
    for i in obj.get(quiz_id):
        res = process_quest(list(i))
        res.extend(quizswap(res[1]))
        res[0] = str(res[0])
        if res[0] not in out.keys():
            out[res[0]] = []
        temp = {}
        temp["qstatement"] = res[2]
        temp["options"] = res[3]
        temp["copt"] = res[4]
        out[res[0]] = temp
    return out


def timegate(temp):
    # [1, 1, 'Quiz1', '2025-03-01 09:00', '2025-03-14 12:59', '1', 'Introduction to quiz system']
    cur = datetime.now()
    start = datetime.strptime(temp["start"], "%Y-%m-%dT%H:%M")
    end = datetime.strptime(temp["end"], "%Y-%m-%dT%H:%M")
    return ( cur >= start and cur <= end )

def userswap(id):
    obj = dbm.users()
    return obj.username(id)

def subswap(id):
    obj = dbm.subject()
    return obj.name(id)

def chapswap(id):
    obj = dbm.chapter()
    temp = [ obj.name(id) ]
    temp.append( subswap(obj.getsubject(id)) )
    return temp

def quizswap(id):
    obj = dbm.quiz()
    temp = [ obj.name(id) ]
    temp.extend(chapswap(obj.getchapter(id)))
    return temp

def process_quest(q,rm=False):
    copt = q[-1]
    opt = [ x for x in q[3:-1] if(x != "" or not rm)]
    q = q[:3]
    q.extend([opt,copt])
    return q


def check(key,data,strict=False):
    for x in data:
        for i in x:
            i = str(i).lower()
            if(not strict):
                if(key in i or key == i):
                    return x
            else:
                if(key == i):
                    return x
    return False

from flask import jsonify

def search(query, admin=False):
    match query[0].lower():
        case "user":
            if not admin:
                return jsonify({"error": "Unauthorized action"}), 403
            
            obj = dbm.users()
            result = check(query[1], obj.get(),strict=True)
            if result:
                return jsonify({"type": "user", "result": result})
            else:
                return jsonify({"error": f"No { query[0] } found for \'{ query[1] }\'"}), 404

        case "subject":
            obj = dbm.subject()
            result = check(query[1], obj.get())
            if result:
                return jsonify({"type": "subject", "result": result})
            else:
                return jsonify({"error": f"No { query[0] } found for \'{ query[1] }\'"}), 404

        case "chapter":
            obj = dbm.chapter()
            result = check(query[1], obj.get())
            if result:
                result = list(result)
                result[1] = subswap(result[1])
                return jsonify({"type": "chapter", "result": result})
            else:
                return jsonify({"error": f"No { query[0] } found for \'{ query[1] }\'"}), 404

        case "quiz":
            obj = dbm.quiz()
            result = check(query[1], obj.get())
            if result:
                result = list(result)
                result.extend(chapswap(result[1]))
                return jsonify({"type": "quiz", "result": result})
            else:
                return jsonify({"error": f"No { query[0] } found for \'{ query[1] }\'"}), 404

        case "question":
            obj = dbm.questions()
            result = check(query[1], obj.get())
            if result:
                result = list(result)
                result = process_quest(result)
                result.extend(quizswap(result[1]))
                if(not admin):
                    result.pop(4)
                return jsonify({"type": "question", "result": result})
            else:
                return jsonify({"error": f"No { query[0] } found for \'{ query[1] }\'"}), 404

        case _:
            return jsonify({"error": "Invalid search type"}), 400
