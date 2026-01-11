import random
import math
from questions_helpers import randomize_options, make_question

def q1(ran_num):
    random.seed(ran_num*4)
    var1 = random.randint(600, 800)
    question = f'1. The pressure of a gas in a flask is measured to be {var1} mmHg using a mercury-filled manometer. What is this pressure in pascal?'
    ans = "{0:.2f}".format(var1*133.3223684) + ' Pa'
    options = randomize_options([ans, "{0:.2f}".format(var1*133.3223684/760.0) + ' Pa', "{0:.2f}".format(var1*133.3223684/1000.0) + ' Pa', "{0:.2f}".format(var1*133.3223684/100000.0) + ' Pa'], ran_num)
    res = make_question('q1', question, ans, options)
    return res

def q2(ran_num):
    random.seed(ran_num+4)
    var1 = random.randint(600, 800)
    question = f'2 The pressure of a gas in a flask is measured to be {var1} mmHg using a mercury-filled manometer. What is this pressure in atmosphere'
    ans = "{0:.2f}".format(var1/760.0) + ' atm'
    options = randomize_options([ans, "{0:.2f}".format(var1*133.3223684) + ' atm', "{0:.2f}".format(var1) + ' atm', "{0:.2f}".format(var1+760) + ' atm'], ran_num-3)
    res = make_question('q2', question, ans, options)
    return res

def q3(ran_num):
    ans = '0.991 atm'
    options = randomize_options(['1.01 atm', '1.13 atm', '0.991 atm', '0.987 atm'], ran_num+3)
    res = make_question('q3', '3.', ans, options, 'lc15_q3.jpg')
    return res

def q4(ran_num):
    ans = '1.00 x 10^5 Pa'
    options = randomize_options(['1.00 x 10^8 Pa', '1.00 x 10^7 Pa', '1.00 x 10^6 Pa', '1.00 x 10^5 Pa'], ran_num+4)
    res = make_question('q4', '4.', ans, options, 'lc15_q4.jpg')
    return res

def q5(ran_num):
    ans = '753 mmHg'
    options = randomize_options(['0.753 mmHg', '753 mmHg', '0.991 mmHg', '0.987 mmHg'], ran_num+5)
    res = make_question('q5', '5', ans, options, 'lc15_q5.jpg')
    return res

def q6(ran_num):
    ans = '10.2 m'
    options = randomize_options(['10.2 m', '10.2 mm', '55.5 mm', '55.5 m'], ran_num+6)
    res = make_question('q6', '6.', ans, options, 'lc15_q6.jpg')
    return res

def q7(ran_num):
    ans = '813 mmHg'
    options = randomize_options(['760.053 mmHg', '707 mmHg', '759.947 mmHg', '813 mmHg'], ran_num+7)
    res = make_question('q7', '7.', ans, options, 'lc15_q7.jpg')
    return res

def q8(ran_num):
    ans = '1.07 atm'
    options = randomize_options(['1.13 atm', '0.930 atm', '1.07 atm', '0.870 atm'], ran_num+8)
    res = make_question('q8', '8.', ans, options, 'lc15_q8.jpg')
    return res

def q9(ran_num):
    ans = '707 mmHg'
    options = randomize_options(['707 mmHg', '760.053 mmHg', '759.947 mmHg', '813 mmHg'], ran_num+9)
    res = make_question('q9', '9.', ans, options, 'lc15_q9.jpg')
    return res

def q10(ran_num):
    ans = '94.3 kPa'
    options = randomize_options(['1.08 x 10^5 kPa', '9.43 x 10^4 kPa', '94.3 kPa', '108 kPa'], ran_num+10)
    res = make_question('q10', "10." , ans, options, "lc15_q10.jpg")
    return res


def learning_check_15(username):
    seed = (int(username[4:6]) * 117) + int(username[7:])
    random.seed(seed*7)
    questions = []
    ran_num = random.randint(1000000, 9999999)
    questions.append(q1(ran_num))
    questions.append(q2(ran_num))
    questions.append(q3(ran_num))
    questions.append(q4(ran_num))
    questions.append(q5(ran_num))
    questions.append(q6(ran_num))
    questions.append(q7(ran_num))
    questions.append(q8(ran_num))
    questions.append(q9(ran_num))
    questions.append(q10(ran_num))
    return questions