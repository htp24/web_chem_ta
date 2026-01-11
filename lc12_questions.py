import random
import math
from questions_helpers import randomize_options, make_question

def q1(ran_num):
    res = make_question('q1', '1.', 'A, D', ['A, C', 'A, D', 'B, C', 'C, D'], 'lc12_q1.jpg')
    return res

def q2(ran_num):
    res = make_question('q2', '2.', 'C', ['A', 'B', 'C', 'D'], 'lc12_q2.jpg')
    return res

def q3(ran_num):
    res = make_question('q3', '3', 'D', ['A', 'B', 'C', 'D'], 'lc12_q3.jpg')
    return res

def q4(ran_num):
    res = make_question('q4', '4', 'B', ['A', 'B', 'C', 'D'], 'lc12_q4.jpg')
    return res

def q5(ran_num):
    res = make_question('q5', '5', 'A', ['A', 'B', 'C', 'D'], 'lc12_q5.jpg')
    return res

def q6(ran_num):
    res = make_question('q6', '6', 'B', ['A', 'B', 'C', 'D'], 'lc12_q6.jpg')
    return res

def q7(ran_num):
    res = make_question('q7', '7', 'A', ['A', 'B', 'C', 'D'], 'lc12_q7.jpg')
    return res

def q8(ran_num):
    res = make_question('q8', '8', 'D', ['A', 'B', 'C', 'D'], 'lc12_q8.jpg')
    return res

def q9(ran_num):
    res = make_question('q9', '9', 'B', ['A', 'B', 'C', 'D'], 'lc12_q9.jpg')
    return res

def q10(ran_num):
    res = make_question('q10', '10.', 'C, E', ['A, B', 'B, C', 'C, E', 'A, D'], 'lc12_q10.jpg')
    return res

def learning_check_12(username):
    seed = (int(username[4:6]) * 117) + int(username[7:])
    random.seed(seed-7)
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