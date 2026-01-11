import os
import re

#from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session, send_from_directory, url_for
from flask_session import Session
from tempfile import mkdtemp
from werkzeug.security import check_password_hash, generate_password_hash
import random
from math import ceil

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.sql import func
from functools import wraps

from helpers import apology, login_required, check_password, learning_check, message

def manage_session(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):

        # MANUAL PRE PING
        try:
            db.session.execute("SELECT 1;")
            db.session.commit()
        except:
            db.session.rollback()
        finally:
            db.session.close()

        # SESSION COMMIT, ROLLBACK, CLOSE
        try:
            res = f(*args, **kwargs)
            db.session.commit()
            return res
        except Exception as e:
            db.session.rollback()
            raise e
            # OR return traceback.format_exc()
        finally:
            db.session.close()
    return decorated_function

app = Flask(__name__)
app.app_context().push()
app.config['SQLALCHEMY_DATABASE_URI'] = ""
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {'pool_recycle' : 280}
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = ''
app.config["DEBUG"] = True
app.config["SESSION_FILE_DIR"] = "./flask_session_cache"
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"

from models import *
db.init_app(app)

@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    id = session["user_id"]
    num = int(random.random() * 10000)
    num = num%12
    meme = "chem_meme_" + str(num) + '.jpg'
    return render_template("index.html", meme=meme)


@app.route("/lc/<int:lc_num>", methods=["GET", "POST"]) #TODO:front-end
@manage_session
@login_required
def lc_questions(lc_num):
    id = session["user_id"]
    user = Users.query.get(id)
    username = user.username
    questions = learning_check(username, lc_num) #TODO: do this learning check thing
    done_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
    waiting_list = [21]

    if request.method == 'GET':
        if LcSubmission.query.filter_by(lc_num=lc_num, student_id=username).all():
            #Adjust this condition to not show result immediately
            if lc_num in waiting_list:
                return render_template('waiting.html')
            tmp = LcScores.query.filter_by(lc_num=lc_num, student_id=username).all()[0]
            score = tmp.score
            submission = LcSubmission.query.filter_by(lc_num=lc_num, student_id=username)[0]
            submission = submission.__dict__
            msg = message(lc_num)
            return render_template('lc_done.html',lc_num=lc_num, questions=questions, submission=submission, score=score, message=msg)

        return render_template('lc.html', lc_num=lc_num, questions=questions)

    elif request.method == 'POST':
        if LcSubmission.query.filter_by(lc_num=lc_num, student_id=username).all():
            return redirect('/lc/' + str(lc_num))
        elif lc_num in done_list:
            return apology("Sorry, the deadline is over so your answer won't be recorded, but you can still review the question for your reference", 400)
        score = 0
        row_data = {'lc_num': lc_num, 'student_id': username}
        for question in questions:
            if request.form.get(question['number']) == question['answer']:
                score += 1
            row_data[question['number']] = request.form.get(question['number'])
        score = round((score * 100.0 / len(questions)), 2)
        row = LcSubmission(**row_data)
        score = LcScores(lc_num=lc_num, student_id=username, score=score)
        db.session.add(row)
        db.session.add(score)
        db.session.commit()
        return redirect('/lc/' + str(lc_num))


@app.route("/register", methods=["GET", "POST"])
@manage_session
def register():
    """Register user"""

    # /register reached via POST
    if request.method == "POST":
        users = Users.query.all()
        usernames = [user.username for user in users]

        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 400)

        # Ensure username does not exist
        elif request.form.get("username") in usernames:
            return apology("username already exists", 400)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 400)

        # Ensure password match password confirmation
        elif request.form.get("password") != request.form.get("confirmation"):
            return apology("password does not match password confirmation", 400)

        username = request.form.get("username")
        rex = re.compile("^[B]{1}[0-9]{8}$")
        password = request.form.get("password")
        if not rex.match(username):
            return apology("wrong username format (B1XXXXXXX)", 400)
        elif not check_password(password):
            return apology("password must be at least 8 characters long and contain at least 1 letter and 1 number", 400)

        # Add username and hash into db
        hash = generate_password_hash(request.form.get("password"), method='pbkdf2:sha256', salt_length=8)
        row = Users(username=request.form.get("username"), hash=hash)
        db.session.add(row)
        db.session.commit()
        return redirect("/login")

    # /register reached via GET
    else:
        return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
@manage_session
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":

        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = Users.query.filter_by(username=request.form.get("username")).all()
        if len(rows) != 1 or not check_password_hash(rows[0].hash, request.form.get("password")):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0].id

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")

@app.route("/logout")
@manage_session
def logout():
    session.clear()
    return redirect("/")

@app.route("/changepassword", methods=["GET", "POST"])
@manage_session
@login_required
def changepassword():
    id = session["user_id"]
    user = Users.query.get(id)
    if request.method == "POST":
        old_password = request.form.get("old_password")
        old_password_hash = Users.query.get(id)
        old_password_hash = old_password_hash.hash
        if not check_password_hash(old_password_hash, old_password):
            return apology("old password incorrect", 400)
        new_password = request.form.get("new_password")
        new_password_hash = generate_password_hash(new_password, method='pbkdf2:sha256', salt_length=8)
        user.hash = new_password_hash
        db.session.commit()
        return redirect("/logout")

    elif request.method == "GET":
        return render_template("changepassword.html")


@app.route("/score", methods=["GET"]) #DONE
@manage_session
@login_required
def score():
    id = session["user_id"]
    #new
    user = Users.query.get(id)
    username = user.username
    scores = LcScores.query.filter_by(student_id=username).all()
    return render_template("score.html", scores = scores)
