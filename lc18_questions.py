import random
import math
from questions_helpers import randomize_options, make_question

def q1(ran_num):
    question = '1. Determine the root-mean-square speed of N<sub>2</sub> molecules at 25<sup>o</sup>C'
    options = randomize_options(['387 m/s', '515 m/s', '623 m/s', '751 m/s'], ran_num)
    ans = '515 m/s'
    res = make_question('q1', question, ans, options)
    return res

def q2(ran_num):
    question = '2. The root-mean-square speed of O<sub>2</sub> molecules at T<sub>1</sub> <sup>o</sup>C is 300 m/s. Determine the root-mean-square speed of N<sub>2</sub> molecules at at T<sub>1</sub> <sup>o</sup>C.'
    options = randomize_options(['321 m/s', '343 m/s', '515 m/s', '751 m/s'], ran_num-2)
    ans = '321 m/s'
    res = make_question('q2', question, ans, options)
    return res

def q3(ran_num):
    question = '3. At what temperature would CO<sub>2</sub> molecules have a root-mean-square speed equal to that of SO<sub>2</sub> at 25<sup>o</sup>C?'
    options = randomize_options(['-36 degree Celsius', '-68 degree Celsius', '40.8 degree Celsius', '200 degree Celsius'], ran_num-3)
    ans = '-68 degree Celsius'
    res = make_question('q3', question, ans, options)
    return res

def q4(ran_num):
    question = '4. At a specific condition, the effusion rate of helium is 130 m/s. Calculate the effusion rate for oxygen at the same condition.'
    options = randomize_options(['1040 m/s', '368 m/s', '16.3 m/s', '46.0 m/s'], ran_num-4)
    ans = '46.0 m/s'
    res = make_question('q4', question, ans, options)
    return res

def q5(ran_num):
    question = '5. If it takes 3.52 s for 10.0 mL of helium to effuse through a hole in a container at a particular temperature and pressure, how long would it take 10.0 mL of oxygen to effuse from the same container at the same temperature and pressure?'
    ans = '9.96 s'
    options = randomize_options(['9.96 s', '8.96 s', '7.96 s', '6.96 s'], ran_num-5)
    res = make_question('q5', question, ans, options)
    return res

def q6(ran_num):
    question = '6. If 0.110 mol of an unknown gas effuses through a hole in the plate in the same time it takes 0.163 mol of argon to effuse through the same hole under the same condition, what is the molecular weight of the unknown gas?'
    options = randomize_options(['78 g/mol', '88 g/mol', '98 g/mol', '108 g/mol'], ran_num-6)
    ans = '88 g/mol'
    res = make_question('q6', question, ans, options)
    return res

def q7(ran_num):
    question = '7. The volume of a 3.2 g sample of oxygen gas at 0.0<sup>o</sup>C is 224 mL. Estimate the pressure of this gas with a real gas model.'
    ans = '9.88 atm'
    options = randomize_options(['9.88 atm', '8.00 atm', '6.88 atm', '10.0 atm'], ran_num-7)
    res = make_question('q7', question, ans, options)
    return res

def learning_check_18(username):
    seed = (int(username[4:6]) * 117) + int(username[7:])
    random.seed(seed+90)
    questions = []
    ran_num = random.randint(1000000, 9999999)
    questions.append(q1(ran_num))
    questions.append(q2(ran_num))
    questions.append(q3(ran_num))
    questions.append(q4(ran_num))
    questions.append(q5(ran_num))
    questions.append(q6(ran_num))
    questions.append(q7(ran_num))
    return questions