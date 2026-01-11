import random
import math
from questions_helpers import randomize_options, make_question

def q1(ran_num):
    variables1 = [['K', '+', '19', '18'], ['Mg', '2+', '12', '10'], ['Al', '3+', '13', '10'], ['O', '2-', '8', '10'], ['Cl', '-', '17', '18']]
    random.seed(ran_num)
    var1 = random.choice(variables1)
    question = f'1. How many protons are there in this ion? {var1[0]}<sup>{var1[1]}</sup>'
    ans = var1[2]
    options = randomize_options([var1[3], var1[2], str(int(var1[2]) + int(var1[3])), str(int(ans)*2)], ran_num+3)
    res = make_question('q1', question, ans, options)
    return res

def q2(ran_num):
    variables1 = [['K', '+', '19', '18'], ['Mg', '2+', '12', '10'], ['Al', '3+', '13', '10'], ['O', '2-', '8', '10'], ['Cl', '-', '17', '18']]
    random.seed(ran_num+7)
    var1 = random.choice(variables1)
    question = f'2. How many electrons are there in this ion? {var1[0]}<sup>{var1[1]}</sup>'
    ans = var1[3]
    options = randomize_options([var1[3], var1[2], str(int(var1[2]) + int(var1[3])), str(int(ans)*2)], ran_num)
    res = make_question('q2', question, ans, options)
    return res

def q3(ran_num):
    variables1 = [['K', '+', '19', '18'], ['Mg', '2+', '12', '10'], ['Al', '3+', '13', '10'], ['O', '2-', '8', '10'], ['Cl', '-', '17', '18']]
    random.seed(ran_num-4)
    var1 = random.choice(variables1)
    question = f'3. How many charged particles are there in this ion? {var1[0]}<sup>{var1[1]}</sup>'
    ans = str(int(var1[2]) + int(var1[3]))
    options = randomize_options([var1[3], var1[2], str(int(var1[2]) + int(var1[3])), str(int(ans*2))], ran_num+1)
    res = make_question('q3', question, ans, options)
    return res

def q4(ran_num):
    variables1 = [['K', '+', '19', '18'], ['Mg', '2+', '12', '10'], ['Al', '3+', '13', '10'], ['O', '2-', '8', '10'], ['Cl', '-', '17', '18']]
    random.seed(ran_num//2)
    var1 = random.choice(variables1)
    question = f'4. Calculate the charge of this ion in Coulomb? {var1[0]}<sup>{var1[1]}</sup>'
    ans = '{0:.2f}'.format(1.60 * (int(var1[2]) - int(var1[3]))) + ' x 10^-19 C'
    options = randomize_options([ans, '{0:.2f}'.format((-1.60) * (int(var1[2]) - int(var1[3]))) + ' x 10^-19 C', '{0:.2f}'.format(3.20 * (int(var1[2]) - int(var1[3]))) + ' x 10^-19 C', '{0:.2f}'.format((-3.20) * (int(var1[2]) - int(var1[3]))) + ' x 10^-19 C'], ran_num)
    res = make_question('q4', question, ans, options)
    return res

def q5(ran_num):
    variables1 = [['PO<sub>4</sub><sup>3-</sup>', '47', '50', '23', '26'], ['NH<sub>4</sub><sup>+</sup>', '11', '10', '8', '7'], ['SO<sub>4</sub><sup>2-</sup>', '48', '50', '24', '26'], ['SO<sub>3</sub><sup>2-</sup>', '40', '42', '24', '26']]
    random.seed(ran_num)
    var1 = random.choice(variables1)
    question = f'5. How many protons are there in this ion? {var1[0]}'
    ans = var1[1]
    options = randomize_options([var1[1], var1[2], var1[3], var1[4]], ran_num+3)
    res = make_question('q5', question, ans, options)
    return res

def q6(ran_num):
    variables1 = [['NH<sub>4</sub><sup>+</sup>', '11', '10', '8', '7'], ['SO<sub>4</sub><sup>2-</sup>', '48', '50', '24', '26'], ['SO<sub>3</sub><sup>2-</sup>', '40', '42', '24', '26'], ['PO<sub>4</sub><sup>3-</sup>', '47', '50', '23', '26']]
    random.seed(ran_num)
    var1 = random.choice(variables1)
    question = f'6. How many electrons are there in this ion? {var1[0]}'
    ans = var1[2]
    options = randomize_options([var1[1], var1[2], var1[3], var1[4]], ran_num+1)
    res = make_question('q6', question, ans, options)
    return res

def q7(ran_num):
    variables1 = [['SO<sub>4</sub><sup>2-</sup>', '48', '50', '24', '26'], ['SO<sub>3</sub><sup>2-</sup>', '40', '42', '24', '26'], ['PO<sub>4</sub><sup>3-</sup>', '47', '50', '23', '26'], ['NH<sub>4</sub><sup>+</sup>', '11', '10', '8', '7']]
    random.seed(ran_num)
    var1 = random.choice(variables1)
    question = f'7. How many protons are there in this ion? {var1[0]}'
    ans = var1[1]
    options = randomize_options([var1[1], var1[2], var1[3], var1[4]], ran_num+3)
    res = make_question('q7', question, ans, options)
    return res

def q8(ran_num):
    variables1 = [['SO<sub>3</sub><sup>2-</sup>', '40', '42', '24', '26'], ['PO<sub>4</sub><sup>3-</sup>', '47', '50', '23', '26'], ['NH<sub>4</sub><sup>+</sup>', '11', '10', '8', '7'], ['SO<sub>4</sub><sup>2-</sup>', '48', '50', '24', '26']]
    random.seed(ran_num)
    var1 = random.choice(variables1)
    question = f'8. How many electrons are there in this ion? {var1[0]}'
    ans = var1[2]
    options = randomize_options([var1[1], var1[2], var1[3], var1[4]], ran_num+1)
    res = make_question('q8', question, ans, options)
    return res

def q9(ran_num):
    res = make_question('q9', '9.', 'C', ['A', 'B', 'C', 'D', 'C, D'], 'lc6_q9.jpg')
    return res

def q10(ran_num):
    random.seed(ran_num*9)
    variables1 = ['Fe', 'Cu', 'Ba']
    var1 = random.choice(variables1)
    variables2 = ['CO<sub>3</sub>', 'SO<sub>4</sub>']
    var2 = random.choice(variables2)
    question = f'10. Molecular compound A contains 2 nitrogen atoms and 4 oxygen atoms.<br>Ionic compound B is composed of {var1}<sup>2+</sup> and {var2}<sup>2-</sup>.<br>Respectively, the chemical formulas of A and B are:'
    options = randomize_options([f'NO<sub>2</sub> and {var1}{var2}', f'NO<sub>2</sub> and {var1}<sub>2</sub>({var2})<sub>2</sub>', f'N<sub>2</sub>O<sub>4</sub> and {var1}{var2}', f'N<sub>2</sub>O<sub>4</sub> and {var1}<sub>2</sub>({var2})<sub>2</sub>'], ran_num +2)
    ans = options.index(f'N<sub>2</sub>O<sub>4</sub> and {var1}{var2}')
    match ans:
        case 0:
            ans = 'A'
        case 1:
            ans = 'B'
        case 2:
            ans = 'C'
        case 3:
            ans = 'D'
    alphabet = ['A', 'B', 'C', 'D']
    for i in range(4):
        if options[i] == f'N<sub>2</sub>O<sub>4</sub> and {var1}{var2}':
            ans = alphabet[i]
        question += '<br>' + alphabet[i] + '. ' + options[i]
    res = make_question('q10', question, ans, ['A', 'B', 'C', 'D'])
    return res

def q11(ran_num):
    res = make_question('q11', '11.', 'B', ['A', 'B', 'C', 'D'], 'lc6_q11.jpg')
    return res

def q12(ran_num):
    res = make_question('q12', '12.', 'C', ['A', 'B', 'C', 'D'], 'lc6_q12.jpg')
    return res

def q13(ran_num):
    random.seed(ran_num*7)
    variables1 = [['H<sub>3</sub>C - O - CH<sub>3</sub>', 'Ether'], ['H<sub>3</sub>C - CH<sub>3</sub>', 'Hydrocarbon'], ['H<sub>3</sub>C - CH<sub>2</sub> - OH', 'Alcohol'], ['H<sub>3</sub>C - COOH', 'Carboxylic acid']]
    var1 = random.choice(variables1)
    question = f'13. Is {var1[0]} a hydrocarbon, alcohol, ether or carboxylic acid?'
    ans = var1[1]
    res = make_question('q13', question, ans, ['Hydrocarbon', 'Alcohol', 'Ether', 'Carboxylic acid'])
    return res

def q14(ran_num):
    res = make_question('q14', '14.', 'D', ['A', 'B', 'C', 'D'], 'lc6_q14.jpg')
    return res

def q15(ran_num):
    question = '15. What is the formula unit of the following compound? C<sub>2</sub>H<sub>4</sub>O<sub>2</sub>'
    options = randomize_options(['C<sub>2</sub>H<sub>4</sub>O<sub>2</sub>', 'C<sub>4</sub>H<sub>8</sub>O<sub>4</sub>', 'CH<sub>2</sub>O', 'C, H, O'], ran_num + 11)
    alphabet = ['A', 'B', 'C', 'D']
    for i in range(4):
        if options[i] == 'C<sub>2</sub>H<sub>4</sub>O<sub>2</sub>':
            ans = alphabet[i]
        question += '<br>' + alphabet[i] + '. ' + options[i]
    res = make_question('q15', question, ans, ['A', 'B', 'C', 'D'])
    return res

def q16(ran_num):
    res = make_question('q16', '16.', 'A, D', ['A, B', 'A, D', 'B, C', 'B, D'], 'lc6_q16.jpg')
    return res

def q17(ran_num):
    random.seed(ran_num)
    var1 = int(random.random() * 1000) / 100.0
    if var1 < 1.0:
        var1 += 3.0
    var1 = '{0:.2f}'.format(var1) + ' x 10^13'
    variables2 = [['Fe<sub>2</sub>(SO<sub>4</sub>)<sub>3</sub>', 2, 3, 5, 17], ['FeSO<sub>4</sub>', 3, 4, 2, 6], ['Cu(NO<sub>3</sub>)<sub>2</sub>', 4, 2, 3, 9]]
    var2 = random.choice(variables2)
    question = f'17. A small crystal of {var2[0]} contains {var1} formula units of {var2[0]}. What is the total number of ions (cations and anions) that makes up this crystal?'
    ans = str(var2[3]) + ' x ' + var1 + ' ions'
    options = randomize_options([ans, str(var2[1]) + ' x ' + var1 + ' ions' , str(var2[2]) + ' x ' + var1 + ' ions', str(var2[4]) + ' x ' + var1 + ' ions', var1 + ' ions'], ran_num)
    res = make_question('q17', question, ans, options)
    return res

def q18(ran_num):
    random.seed(ran_num + 1)
    var1 = int(random.random() * 1000) / 100.0
    if var1 < 1.0:
        var1 += 3.0
    var1 = '{0:.2f}'.format(var1) + ' x 10^13'
    variables2 = [['Fe<sub>2</sub>(SO<sub>4</sub>)<sub>3</sub>', 2, 3, 5, 17], ['FeSO<sub>4</sub>', 1, 4, 2, 6], ['Cu(NO<sub>3</sub>)<sub>2</sub>', 1, 2, 3, 9]]
    var2 = random.choice(variables2)
    question = f'18. A small crystal of {var2[0]} contains {var1} formula units of {var2[0]}. What is the total number of cations in this crystal?'
    ans = str(var2[1]) + ' x ' + var1 + ' ions'
    options = randomize_options([ans, str(var2[3]) + ' x ' + var1 + ' ions' , str(var2[2]) + ' x ' + var1 + ' ions', str(var2[4]) + ' x ' + var1 + ' ions'], ran_num+3)
    res = make_question('q18', question, ans, options)
    return res

def q19(ran_num):
    options = randomize_options(['Magnesium', 'Beryllium', 'Calcium', 'Barium'], ran_num-2)
    res = make_question('q19', '19.', 'Magnesium', options, 'lc6_q19.jpg')
    return res

def q20(ran_num):
    options = randomize_options(['Carbon', 'Nitrogen', 'Oxygen', 'Sulfur'], ran_num+8)
    res = make_question('q20', '20.', 'Sulfur', options, 'lc6_q20.jpg')
    return res

def learning_check_6(username):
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
    questions.append(q11(ran_num))
    questions.append(q12(ran_num))
    questions.append(q13(ran_num))
    questions.append(q14(ran_num))
    questions.append(q15(ran_num))
    questions.append(q16(ran_num))
    questions.append(q17(ran_num))
    questions.append(q18(ran_num))
    questions.append(q19(ran_num))
    questions.append(q20(ran_num))
    return questions