import random
import math
from questions_helpers import randomize_options, make_question
'<math class="chem"><mmultiscripts><mi>Sn</mi><none /><mrow><mi>119</mi><mo>+</mo></mrow><mprescripts /><mn>50</mn><mn>119</mn></mmultiscripts>th></math>'
'<math class="chem"><mmultiscripts><mi>{var1[1][0]}</mi><none /><mprescripts /><mn>{var1[1][2]}</mn><mn>{var1[1][1]}</mn></mmultiscripts>th></math>'
def q1(ran_num):
    question = '1. Calculate the relative mass of oxygen atom and hydrogen atom in water, H<sub>2</sub>O.'
    ans = '15.80'
    options = randomize_options(['16.00', '1.01', ans, '7.92'], ran_num)
    res = make_question('q1', question, ans, options)
    return res

def q2(ran_num):
    question = '2. Calculate the relative mass of oxygen atom and hydrogen atom in hydrogen peroxide, H<sub>2</sub>O<sub>2</sub>.'
    ans = '15.80'
    options = randomize_options(['32.00', '2.02', ans, '7.92'], ran_num)
    res = make_question('q2', question, ans, options)
    return res

def q3(ran_num):
    res = make_question('q3', '3.', 'C', ['A', 'B', 'C', 'D'], 'lc5_q3.jpg')
    return res

def q4(ran_num):
    variables1 = [['bromine', ['Br', '79', '35'], ['Br', '81', '35'], 78.92, 80.92, 50.69, 49.31], ['chlorine', ['Cl', '35', '17'], ['Cl', '37', '17'], 34.97, 36.97, 75.85, 24.85]]
    var1 = variables1[ran_num % len(variables1)]
    question = f'4. Calculate the weight of {var1[0]} using the following data.<br><span style="font-weight:normal"><table class="table table-bordered"><tr><th>Isotope</th><th>Isotopic Mass (amu)</th><th>Fractional Abundance (%)</th></tr><tr><td><math class="chem"><mmultiscripts><mi>{var1[1][0]}</mi><none /><mrow></mrow><mprescripts /><mn>{var1[1][2]}</mn><mn>{var1[1][1]}</mn></mmultiscripts>th></math></td><td>{var1[3]}</td><td>{var1[5]}</td></tr><tr><td><math class="chem"><mmultiscripts><mi>{var1[2][0]}</mi><none /><mrow></mrow><mprescripts /><mn>{var1[2][2]}</mn><mn>{var1[2][1]}</mn></mmultiscripts>th></math></td><td>{var1[4]}</td><td>{var1[6]}</td></tr></table></span>'
    ans = '{0:.2f}'.format((var1[3]*var1[5] + var1[4]*var1[6])/100) + ' amu'
    options = randomize_options(['{0:.2f}'.format((var1[3]*var1[6] + var1[4]*var1[5])/100) + ' amu', '{0:.2f}'.format((var1[3]*var1[5] + var1[4]*var1[6])) + ' amu', ans, '{0:.2f}'.format((var1[3]*var1[6] + var1[4]*var1[5])) + ' amu'], ran_num+2)
    res = make_question('q4', question, ans, options)
    return res

def q5(ran_num):
    variables1 = [['Cu', 63.55, [63, 62.93, 0.6915], [65, 64.93, 0.3085]], ['Ga', 69.72, [69, 68.93, 0.6011], [71, 70.92, 0.3989]], ['Ag', 107.87, [107, 106.91, 0.5184], [109, 108.90, 0.4816]], ['K', 39.10, [39, 38.96, 0.9326], [41, 40.96, 0.0673]]]
    var1 = variables1[ran_num % len(variables1)]
    question = f'5. Element X has an atomic weight of {var1[1]} amu. Element X has two isotopes: X-{var1[2][0]} and X-{var1[3][0]}. The X-{var1[2][0]} isotope has a fractional abundance of {var1[2][2]} and an isotopic mass of {var1[2][1]}. What is the isotopic mass of the X-{var1[3][0]}?'
    ans = '{0:.2f}'.format(var1[3][1]) + ' amu'
    options = randomize_options([ans, '{0:.2f}'.format(var1[3][1] + (ran_num % 3) + 3) + ' amu', '{0:.2f}'.format(var1[3][1] - 4) + ' amu', '{0:.2f}'.format(var1[3][1] + 2) + ' amu'], ran_num+2)
    res = make_question('q5', question, ans, options)
    return res

def q6(ran_num):
    variables1 = [['Cu', 63.55, [63, 62.93, 0.6915], [65, 64.93, 0.3085]], ['Ga', 69.72, [69, 68.93, 0.6011], [71, 70.92, 0.3989]], ['Ag', 107.87, [107, 106.91, 0.5184], [109, 108.90, 0.4816]]]
    var1 = variables1[ran_num % len(variables1)]
    question = f'6. Element Y has two natural isotopes: Y-{var1[2][0]} and Y-{var1[3][0]}. The atomic weight of Y is {var1[1]}. The isotopic mass of Y-{var1[2][0]} and Y-{var1[3][0]} is {var1[2][1]} amu and {var1[3][1]} amu, respectively. Calculate the fractional abundance of Y-{var1[3][0]}.'
    ans = '{0:.4f}'.format(var1[3][2])
    options = randomize_options([ans, '{0:.4f}'.format(var1[3][2]) + ' %', '{0:.4f}'.format(var1[2][2]), '{0:.4f}'.format(var1[2][2]) + ' %'], ran_num)
    res = make_question('q6', question, ans, options)
    return res

def q7(ran_num):
    question = '7. Identify the group and period of Se in the periodic table. Decide whether Se is a metal, nonmetal, or metalloid.<br><br>A. Group 6A, Period 4, Nonmetal.<br><br>B. Group 16, Period 4, Nonmetal.<br><br>C. Both A and B are correct<br><br>D. Group 7A, Period 4, Metal.'
    ans = 'Both A and B are correct'
    res = make_question('q7', question, ans, ['Group 6A, Period 4, Nonmetal.', 'Group 16, Period 4, Nonmetal.', ans, 'Group 7A, Period 4, Metal.'])
    return res

def learning_check_5(username):
    seed = (int(username[4:6]) * 100) + int(username[7:])
    random.seed(seed + 9775)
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