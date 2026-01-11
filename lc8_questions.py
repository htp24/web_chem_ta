import random
import math
from questions_helpers import randomize_options, make_question
#&rarr;   &nbps;
abcd = ['A', 'B', 'C', 'D']

def q1(ran_num):
    variables1 = [['nitric oxide', 'C'], ['nitrogen dioxide', 'D']]
    var1 = variables1[ran_num % len(variables1)]
    question = f'1. Choose the correct chemical equation of the following reaction:<br>Copper reacts with nitric acid to produce copper (II) nitrate, {var1[0]} and water.<br>'
    question += '<br>A. Cu (s) + HNO<sub>2</sub> (aq) &rarr; Cu(NO<sub>2</sub>)<sub>2</sub> (aq) + NO (g) + H<sub>2</sub>O (l)<br><br>B. Cu (s) + HNO<sub>3</sub> (aq) &rarr; CuNO<sub>3</sub> (aq) + NO (g) + H<sub>2</sub>O (l)<br>'
    question += '<br>C. Cu (s) + HNO<sub>3</sub> (aq) &rarr; Cu(NO<sub>3</sub>)<sub>2</sub> (aq) + NO (g) + H<sub>2</sub>O (l)<br><br>D. Cu (s) + HNO<sub>3</sub> (aq) &rarr; Cu(NO<sub>3</sub>)<sub>2</sub> (aq) + NO<sub>2</sub> (g) + H<sub>2</sub>O (l)<br><br>'
    ans = var1[1]
    options = ['A', 'B', 'C', 'D']
    res = make_question('q1', question, ans, options)
    return res

def q2(ran_num):
    question_options = randomize_options(['N<sub>2</sub> (g) + H (g) &rarr; NH<sub>3</sub> (g)', 'N (g) + H<sub>2</sub> (g) &rarr; NH<sub>3</sub> (g)', 'N (g) + 3H (g) &rarr; NH<sub>3</sub> (g)', 'N<sub>2</sub> (g) + H<sub>2</sub> (g) &rarr; NH<sub>3</sub> (g)'], ran_num+3)
    question = '2. Choose the chemical equation of the following reaction:<br>Nitrogen gas reacts with hydrogen gas to produce ammonia gas.<br>'
    ans = ''
    for i in range(4):
        if question_options[i] == 'N<sub>2</sub> (g) + H<sub>2</sub> (g) &rarr; NH<sub>3</sub> (g)':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q2', question, ans, options)
    return res

def q3(ran_num):
    variables1 = [['Mg', 'magnesium'], ['Zn', 'zinc'], ['Ca', 'calcium']]
    var1 = variables1[ran_num % len(variables1)]
    random.seed(ran_num-3)
    variables2 = [['Cl', 'chloride'], ['Br', 'bromide']]
    var2 = random.choice(variables2)
    question = f'3. Choose the chemical equation of the following reaction:<br>{var1[1].capitalize()} reacts with hydro{var2[1].replace("ide", "ic")} acid to produce {var1[1]} {var2[1]} and hydrogen gas.<br>'
    question_options = randomize_options([f'{var1[0]} (s) + H<sub>2</sub>{var2[0]} (aq) &rarr; {var1[0]}{var2[0]} (aq) + H<sub>2</sub> (g)', f'{var1[0]} (s) + H{var2[0]} (aq) &rarr; {var1[0]}{var2[0]} (aq) + H (g)', f'{var1[0]} (s) + H{var2[0]} (aq) &rarr; {var1[0]}{var2[0]}<sub>2</sub> (aq) + H<sub>2</sub> (g)', f'{var1[0]} (s) + H{var2[0]} (aq) &rarr; {var1[0]}{var2[0]}<sub>2</sub> (aq) + H (g)'], ran_num + 4)
    ans = ''
    for i in range(4):
        if question_options[i] == f'{var1[0]} (s) + H{var2[0]} (aq) &rarr; {var1[0]}{var2[0]}<sub>2</sub> (aq) + H<sub>2</sub> (g)':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q3', question, ans, options)
    return res

def q4(ran_num):
    question_options = randomize_options(['H (g) + O (g) &rarr; H<sub>2</sub>O (g)', 'H<sub>2</sub> (g) + O (g) &rarr; H<sub>2</sub>O (g)', 'H<sub>2</sub> (g) + O<sub>2</sub> (g) &rarr; H<sub>2</sub>O (g)', 'H (g) + O<sub>2</sub> (g) &rarr; H<sub>2</sub>O (g)'], ran_num-5)
    question = '4. Choose the chemical equation of the following reaction:<br>Hydrogen gas is burned in oxygen gas to produce water vapor.<br>'
    ans = ''
    for i in range(4):
        if question_options[i] == 'H<sub>2</sub> (g) + O<sub>2</sub> (g) &rarr; H<sub>2</sub>O (g)':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q4', question, ans, options)
    return res

def q5(ran_num):
    question_options = randomize_options(['C (s) + O (g) &rarr; CO (g)', 'C<sub>2</sub> (s) + O<sub>2</sub> (g) &rarr; CO (g)', 'C (s) + O<sub>2</sub> (g) &rarr; CO (g)', 'C (g) + O<sub>2</sub> (g) &rarr; CO<sub>2</sub> (g)'], ran_num-7)
    question = '5. Choose the chemical equation of the following reaction:<br>Carbon is burned in oxygen gas to produce carbon monoxide gas.<br>'
    ans = ''
    for i in range(4):
        if question_options[i] == 'C (s) + O<sub>2</sub> (g) &rarr; CO (g)':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q5', question, ans, options)
    return res

def q6(ran_num):
    question_options = randomize_options(['Al (s) + Br<sub>2</sub> (l) &rarr; AlBr (s)', 'Al (s) + Br<sub>2</sub> (l) &rarr; AlBr<sub>2</sub> (s)', 'Al (s) + Br<sub>2</sub> (l) &rarr; AlBr<sub>3</sub> (s)', 'Al (s) + Br<sub>2</sub> (l) &rarr; AlBr<sub>4</sub> (s)'], ran_num+9)
    question = '6. Choose the chemical equation of the following reaction:<br>Aluminum reacts with bromine to produce aluminum bromine.<br>'
    ans = ''
    for i in range(4):
        if question_options[i] == 'Al (s) + Br<sub>2</sub> (l) &rarr; AlBr<sub>3</sub> (s)':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q6', question, ans, options)
    return res

def q7(ran_num):
    question_options = randomize_options(['Cl<sub>2</sub> (g) + MgI<sub>2</sub> (aq) &rarr; MgCl<sub>2</sub> (aq) + I<sub>2</sub> (s)', 'Cl (g) + MgI<sub>2</sub> (aq) &rarr; MgCl<sub>2</sub> (aq) + I<sub>2</sub> (s)', 'Cl<sub>2</sub> (g) + MgI<sub>2</sub> (aq) &rarr; MgCl<sub>2</sub> (aq) + I (s)', 'Cl (g) + MgI<sub>2</sub> (aq) &rarr; MgCl<sub>2</sub> (aq) + I (s)'], ran_num+7)
    question = '7. Choose the chemical equation of the following reaction:<br>Chlorine reacts with magnesium iodine to produce magnesium chloride and iodine.<br>'
    ans = ''
    for i in range(4):
        if question_options[i] == 'Cl<sub>2</sub> (g) + MgI<sub>2</sub> (aq) &rarr; MgCl<sub>2</sub> (aq) + I<sub>2</sub> (s)':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q7', question, ans, options)
    return res

def q8(ran_num):
    res = make_question('q8', '8.', 'C, D', ['A', 'B', 'C', 'D', 'A, B', 'C, D', 'A, C, D'], 'lc8_q8.jpg')
    return res

def q9(ran_num):
    res = make_question('q9', '9.', 'C', ['A', 'B', 'C', 'D', 'A, C', 'B, D', 'A, B, C, D'], 'lc8_q9.jpg')
    return res

def q10(ran_num):
    res = make_question('q10', '10.', 'A, C, D', ['A', 'B', 'C', 'D', 'A, C', 'B, D', 'A, C, D', 'B, C, D', 'A, B, C, D'], 'lc8_q10.jpg')
    return res

def learning_check_8(username):
    seed = (int(username[4:6]) * 117) + int(username[7:])
    random.seed(seed*9)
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