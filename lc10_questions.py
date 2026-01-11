import random
import math
from questions_helpers import randomize_options, make_question

abcd = ['A', 'B', 'C', 'D', 'E']

def q1(ran_num):
    random.seed(ran_num)
    vars1 = [['C<sub>2</sub>H<sub>6</sub>O', 'ethanol', 46.07], ['C<sub>2</sub>H<sub>6', 'ethane', 30.07], ['C<sub>6</sub>H<sub>6</sub>', 'benzene', 78.11]]
    var1 = vars1[ran_num % len(vars1)]
    var2 = var1[2] * random.randint(1, 4) / 10.0
    question = f'1. Calculate the mass percentage of hydrogen in {"{0:.2f}".format(var2)} g of {var1[1]}, {var1[0]}'
    ans = '{0:.2f}'.format(6.0 / var1[2])
    options = randomize_options(['{0:.2f}'.format(1.0 / var1[2]), '{0:.2f}'.format(6.0 / vars1[0][2]), '{0:.2f}'.format(6.0 / vars1[1][2]), '{0:.2f}'.format(6.0 / vars1[2][2])], ran_num+1)
    res = make_question('q1', question, ans, options)
    return res

def q2(ran_num):
    random.seed(ran_num+3)
    vars1 = [['C<sub>2</sub>H<sub>6</sub>O', 'ethanol', 46.07], ['C<sub>2</sub>H<sub>6', 'ethane', 30.07], ['C<sub>6</sub>H<sub>6</sub>', 'benzene', 78.11]]
    var1 = random.choice(vars1)
    var2 = var1[2] * random.randint(3, 6) / 10.0
    question = f'2. Calculate the mass of hydrogen in {"{0:.2f}".format(var2)} g of {var1[1]}, {var1[0]}'
    ans = '{0:.2f}'.format(6.0 * (var2 / var1[2])) + ' g'
    options = randomize_options(['{0:.2f}'.format(6.0 * (var2 / var1[2])) + ' g', '{0:.2f}'.format(var2 / var1[2]) + ' g', '{0:.2f}'.format(6.0 / var1[2]) + ' g', '{0:.2f}'.format(1.0 / var1[2]) + ' g'], ran_num+4)
    res = make_question('q2', question, ans, options)
    return res

def q3(ran_num):
    random.seed(ran_num-1)
    vars1 = [['C<sub>2</sub>H<sub>6</sub>', 30.07, 2, 6, 'CH<sub>3</sub>'], ['C<sub>6</sub>H<sub>6</sub>', 78.11, 6, 6, 'CH'], ['C<sub>4</sub>H<sub>10</sub>', 58.12, 4, 10, 'C<sub>2</sub>H<sub>5</sub>'], ['C<sub>3</sub>H<sub>6</sub>', 42.08, 3, 6, 'CH<sub>2</sub>']]
    var1 = random.choice(vars1)
    mol_num = random.randint(1, 3) * 0.1
    question = f'3. An organic compound X contains only C, H.<br> An {"{0:.2f}".format(mol_num * var1[1])} mg sample of X is completely burned, giving {"{0:.2f}".format(mol_num * var1[2] * 44.01)} mg CO<sub>2</sub> and {"{0:.2f}".format(mol_num * var1[3] * 9.01)} mg H<sub>2</sub>O. Determine the empirical formula of X.<br>'
    q_options = randomize_options(['CH<sub>3</sub>', 'CH', 'C<sub>2</sub>H<sub>5</sub>', 'CH<sub>2</sub>', var1[0]], ran_num+2)
    ans = ''
    for i in range(5):
        if q_options[i] == var1[4]:
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + q_options[i] + '<br>'
    question += '<br>'
    res = make_question('q3', question, ans, abcd)
    return res

def q4(ran_num):
    res = make_question('q4', '4.', 'A', ['A', 'B', 'C', 'D', 'E', 'F', 'G'], 'lc10_q4.jpg')
    return res

def q5(ran_num):
    res = make_question('q5', '5.', 'B', ['A', 'B', 'C', 'D', 'E', 'F', 'G'], 'lc10_q5.jpg')
    return res

def q6(ran_num):
    res = make_question('q6', '6.', 'B', ['A', 'B', 'C', 'D', 'E', 'F', 'G'], 'lc10_q6.jpg')
    return res

def q7(ran_num):
    res = make_question('q7', '7.', 'C', ['A', 'B', 'C', 'D', 'E', 'F', 'G'], 'lc10_q7.jpg')
    return res

def q8(ran_num):
    res = make_question('q8', '8.', 'C', ['A', 'B', 'C', 'D', 'E', 'F', 'G'], 'lc10_q8.jpg')
    return res

def q9(ran_num):
    var1 = random.randint(10, 20) / 100.0
    question = f'9. A compound consisting of nitrogen and oxygen is analyzed and the empirical formula is found to be NO<sub>2</sub>.<br>Calculate the total mass of a sample of that compound if the mass of N in the compound is {"{0:.2f}".format(var1 * 14.01)} g.'
    ans = '{0:.2f}'.format(var1 * 46.01) + ' g'
    options = randomize_options([ans, '{0:.2f}'.format(var1 * 46.01 * 2) + ' g', '{0:.2f}'.format(var1 * 46.01 * 0.5) + ' g', '{0:.2f}'.format(var1 * 32.0) + ' g'], ran_num+7)
    res = make_question('q9', question, ans, options)
    return res

def q10(ran_num):
    res = make_question('q10', '10.', 'A', ['A', 'B', 'C', 'D'], 'lc10_q10.jpg')
    return res


def learning_check_10(username):
    seed = (int(username[4:6]) * 117) + int(username[7:])
    random.seed(seed+99)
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