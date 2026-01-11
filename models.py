from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.dialects.mysql import INTEGER
db = SQLAlchemy()

class Users(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255))
    hash = db.Column(db.String(255))

class LcSubmission(db.Model):
    __tablename__ = "lc_submission"

    id = db.Column(db.Integer, primary_key=True)
    lc_num = db.Column(INTEGER(unsigned=True))
    student_id = db.Column(db.String(255))
    q1 = db.Column(db.String(255))
    q2 = db.Column(db.String(255))
    q3 = db.Column(db.String(255))
    q4 = db.Column(db.String(255))
    q5 = db.Column(db.String(255))
    q6 = db.Column(db.String(255))
    q7 = db.Column(db.String(255))
    q8 = db.Column(db.String(255))
    q9 = db.Column(db.String(255))
    q10 = db.Column(db.String(255))
    q11 = db.Column(db.String(255))
    q12 = db.Column(db.String(255))
    q13 = db.Column(db.String(255))
    q14 = db.Column(db.String(255))
    q15 = db.Column(db.String(255))
    q16 = db.Column(db.String(255))
    q17 = db.Column(db.String(255))
    q18 = db.Column(db.String(255))
    q19 = db.Column(db.String(255))
    q20 = db.Column(db.String(255))
    q21 = db.Column(db.String(255))
    q22 = db.Column(db.String(255))
    q23 = db.Column(db.String(255))
    q24 = db.Column(db.String(255))
    q25 = db.Column(db.String(255))
    q26 = db.Column(db.String(255))
    q27 = db.Column(db.String(255))
    q28 = db.Column(db.String(255))
    q29 = db.Column(db.String(255))
    q30 = db.Column(db.String(255))
    q31 = db.Column(db.String(255))

class LcScores(db.Model):
    __tablename__ = "lc_scores"

    id = db.Column(db.Integer, primary_key=True)
    lc_num = db.Column(INTEGER(unsigned=True))
    student_id = db.Column(db.String(255))
    score = db.Column(INTEGER(unsigned=True))