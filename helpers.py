import os
import requests
import urllib.parse
import re

from flask import redirect, render_template, request, session
from functools import wraps

from lc1_questions import learning_check_1
from lc2_questions import learning_check_2
from lc3_questions import learning_check_3
from lc4_questions import learning_check_4
from lc5_questions import learning_check_5
from lc6_questions import learning_check_6
from lc7_questions import learning_check_7
from lc8_questions import learning_check_8
from lc9_questions import learning_check_9
from lc10_questions import learning_check_10
from lc11_questions import learning_check_11
from lc12_questions import learning_check_12
from lc13_questions import learning_check_13
from lc14_questions import learning_check_14
from lc15_questions import learning_check_15
from lc16_questions import learning_check_16
from lc17_questions import learning_check_17
from lc18_questions import learning_check_18

def apology(message, code=400):
    """Render message as an apology to user."""
    def escape(s):
        """
        Escape special characters.

        https://github.com/jacebrowning/memegen#special-characters
        """
        for old, new in [("-", "--"), (" ", "-"), ("_", "__"), ("?", "~q"),
                         ("%", "~p"), ("#", "~h"), ("/", "~s"), ("\"", "''")]:
            s = s.replace(old, new)
        return s
    return render_template("apology.html", top=code, bottom=escape(message)), code


def login_required(f):
    """
    Decorate routes to require login.

    https://flask.palletsprojects.com/en/1.1.x/patterns/viewdecorators/
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)
    return decorated_function

def check_password(str):
    # using regular expression to check if a string contains
    # at least one letter and one number
    match = re.search(r'[a-zA-Z]+', str) and re.search(r'[0-9]+', str)
    if match and len(str) > 7:
        return True
    else:
        return False

def learning_check(username, lc_num):
    tmp = dict()
    func = f'questions = learning_check_{lc_num}("{username}")'
    exec(func, None, tmp)
    return tmp['questions']

def message(lc_num):
    msgs = ["Congratulation on your first learning check! If your score is good, then keep up the good work. If it's not as you expected, don't worry, learning check is just a way for you to review and get bonus point, what's important is to know where the mistake is and correct them! I wish you good luck with the rest of the semester!"]
    msgs.append("It was a long and sometimes perhaps confusing learning check, but I hope you can understand why the rules for significant figures are like that. In research we want to only report data that we are confident in and that's the meaning of significant figures!")
    msgs.append("When a problem is complicated, try your best to break it down to smaller parts and summarize the information you have and think about what information you would need to solve a problem.")
    msgs.append("If you do it at the last minute, it will only take a minute - Rion")
    msgs.append("Isotopes are basically different versions of the same element. Some isotopes may have special properties and they can be used in various applications. One of the most well known ones is carbon dating which utilizes the decay of a radioactive isotope of carbon to determine the age of an object containing organic materials.")
    msgs.append("Studying is important but it is also important to take a break between each session, you may go out for a walk during a break or just close your eyes and relax for a minute. This will not only help you remember better but also prevent you from being burn out or overwhelmed.")
    msgs.append("Naming chemical compound can be confusing sometimes, it's best to practice so you can memorize them better. Becareful of similar sounding compounds like nitride, nitrite and nitrate.")
    msgs.append("When writing a chemical equation, make sure each compound is correct and the number of atoms on both sides is equal to each other, if it's not then check the coefficient again. Your quiz 1 is coming, just study before hand, don't cramp and keep a relaxed and calm mind")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    msgs.append("")
    return msgs[int(lc_num)-1]
