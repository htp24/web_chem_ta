import random
import math
from questions_helpers import randomize_options, make_question
'<math class="chem"><mmultiscripts><mi>Sn</mi><none /><mrow><mi>119</mi><mo>+</mo></mrow><mprescripts /><mn>50</mn><mn>119</mn></mmultiscripts>th>'

def q1(ran_num):
    variables1 = [['Sn', 119, 50], ['O', 17, 8], ['K', 41, 19], ['N', 15, 7], ['Ca', 42, 20], ['C', 13, 6], ['Cl', 37, 17], ['Cu', 67, 29]]
    var1 = variables1[ran_num % len(variables1)]
    question = '1. How many protons are in this isotope? <math class="chem"><mmultiscripts><mi>' + var1[0] +  '</mi><none /><mrow></mrow><mprescripts /><mn>' + str(var1[2]) + '</mn><mn>' + str(var1[1]) + '</mn></mmultiscripts>th>'
    ans = str(var1[2])
    options = randomize_options([ans, str(var1[1]), str(var1[1] - var1[2]), str(var1[2]*2)], ran_num + 2)
    res = make_question('q1', question, ans, options)
    return res

def q2(ran_num):
    variables1 = [['Sn', 119, 50], ['O', 17, 8], ['K', 41, 19], ['N', 15, 7], ['Ca', 42, 20], ['C', 13, 6], ['Cl', 37, 17], ['Cu', 67, 29]]
    var1 = variables1[(ran_num+1) % len(variables1)]
    question = '2. How many neutrons are in this isotope? <math class="chem"><mmultiscripts><mi>' + var1[0] +  '</mi><none /><mrow></mrow><mprescripts /><mn>' + str(var1[2]) + '</mn><mn>' + str(var1[1]) + '</mn></mmultiscripts>th>'
    ans = str(var1[1] - var1[2])
    options = randomize_options([ans, str(var1[1]), str(var1[2]), str(var1[2]*2)], ran_num + 2)
    res = make_question('q2', question, ans, options)
    return res

def q3(ran_num):
    variables1 = [['Sn', 119, 50], ['O', 17, 8], ['K', 41, 19], ['N', 15, 7], ['Ca', 42, 20], ['C', 13, 6], ['Cl', 37, 17], ['Cu', 67, 29]]
    var1 = variables1[(ran_num+2) % len(variables1)]
    question = '3. How many electrons are in this isotope? <math class="chem"><mmultiscripts><mi>' + var1[0] +  '</mi><none /><mrow></mrow><mprescripts /><mn>' + str(var1[2]) + '</mn><mn>' + str(var1[1]) + '</mn></mmultiscripts>th>'
    ans = str(var1[2])
    options = randomize_options([ans, str(var1[1]), str(var1[1] - var1[2]), str(var1[2]*2)], ran_num + 4)
    res = make_question('q3', question, ans, options)
    return res

def q4(ran_num):
    variables1 = [['Sn', 119, 50], ['O', 17, 8], ['K', 41, 19], ['N', 15, 7], ['Ca', 42, 20], ['C', 13, 6], ['Cl', 37, 17], ['Cu', 67, 29]]
    var1 = variables1[(ran_num+3) % len(variables1)]
    question = '4. How many charged particles are in this isotope? <math class="chem"><mmultiscripts><mi>' + var1[0] +  '</mi><none /><mrow></mrow><mprescripts /><mn>' + str(var1[2]) + '</mn><mn>' + str(var1[1]) + '</mn></mmultiscripts>th>'
    ans = str(var1[2]*2)
    options = randomize_options([ans, str(var1[2]), str(var1[1] - var1[2]), str(var1[1])], ran_num*2)
    res = make_question('q4', question, ans, options)
    return res

def q5(ran_num):
    variables1 = [['Sn', 119, 50], ['O', 17, 8], ['K', 41, 19], ['N', 15, 7], ['Ca', 42, 20], ['C', 13, 6], ['Cl', 37, 17], ['Cu', 67, 29]]
    var1 = variables1[(ran_num+8) % len(variables1)]
    question = '5. How many positively charged particles are in this isotope? <math class="chem"><mmultiscripts><mi>' + var1[0] +  '</mi><none /><mrow></mrow><mprescripts /><mn>' + str(var1[2]) + '</mn><mn>' + str(var1[1]) + '</mn></mmultiscripts>th>'
    ans = str(var1[2])
    options = randomize_options([ans, str(var1[1]), str(var1[1] - var1[2]), str(var1[2]*2)], ran_num*3)
    res = make_question('q5', question, ans, options)
    return res

def q6(ran_num):
    variables1 = [['Sn', 119, 50], ['O', 17, 8], ['K', 41, 19], ['N', 15, 7], ['Ca', 42, 20], ['C', 13, 6], ['Cl', 37, 17], ['Cu', 67, 29]]
    var1 = variables1[(ran_num*7) % len(variables1)]
    question = '6. How many negatively charged particles are in this isotope? <math class="chem"><mmultiscripts><mi>' + var1[0] +  '</mi><none /><mrow></mrow><mprescripts /><mn>' + str(var1[2]) + '</mn><mn>' + str(var1[1]) + '</mn></mmultiscripts>th>'
    ans = str(var1[2])
    options = randomize_options([ans, str(var1[1]), str(var1[1] - var1[2]), str(var1[2]*2)], ran_num*3)
    res = make_question('q6', question, ans, options)
    return res

def q7(ran_num):
    variables1 = [['Sn', 119, 50], ['O', 17, 8], ['K', 41, 19], ['N', 15, 7], ['Ca', 42, 20], ['C', 13, 6], ['Cl', 37, 17], ['Cu', 67, 29]]
    var1 = variables1[(ran_num+5) % len(variables1)]
    question = '7. How many uncharged particles are in this isotope? <math class="chem"><mmultiscripts><mi>' + var1[0] +  '</mi><none /><mrow></mrow><mprescripts /><mn>' + str(var1[2]) + '</mn><mn>' + str(var1[1]) + '</mn></mmultiscripts>th>'
    ans = str(var1[1] - var1[2])
    options = randomize_options([ans, str(var1[1]), str(var1[2]), str(var1[2]*2+4)], ran_num + 2)
    res = make_question('q7', question, ans, options)
    return res

def q8(ran_num):
    res = make_question('q8', '8.', 'B', ['A', 'B', 'C', 'D'], 'lc4_q8.jpg')
    return res

def q9(ran_num):
    var1 = int(((ran_num//100)%50 + 11)*2)
    question = f'9. Choose the correct equation(s) for the following description: The total number of particles in atom X is {var1}'
    ans = f'2Z + N = {var1}'
    options = randomize_options([f'2Z = {var1}', f'P + E = {var1}', ans, f'Z + N = {var1}'], ran_num)
    res = make_question('q9', question, ans, options)
    return res

def q10(ran_num):
    var1 = int(((ran_num//100)%39 + 17)*2)
    question = f'10. Choose the correct equation(s) for the following description: The total number of charged particles in atom Y is {var1}'
    ans = f'P + E = {var1}'
    options = randomize_options([f'E + N = {var1}', f'2Z + N = {var1}', ans, f'Z + N = {var1}'], ran_num+3)
    res = make_question('q10', question, ans, options)
    return res

def q11(ran_num):
    var1 = int(((ran_num//100)%9 + 10)*2)
    question = f'11. Choose the correct equation(s) for the following description: The total number of charged particles in atom Y is {var1}'
    ans = f'2Z = {var1}'
    options = randomize_options([f'E + N = {var1}', ans, f'2Z + N = {var1}', f'Z + N = {var1}'], ran_num*3)
    res = make_question('q11', question, ans, options)
    return res

def q12(ran_num):
    var1 = int((ran_num)%9 + 7)
    question = f'12. Choose the correct equation(s) for the following description: The total number of the uncharged particles is {var1} less than the number of the charged particles.'
    ans = f'2Z - N = {var1}'
    options = randomize_options([f'2Z = {var1}', f'2Z + N = {var1}', f'N - 2Z = {var1}', ans], ran_num*2)
    res = make_question('q12', question, ans, options)
    return res

def q13(ran_num):
    var1 = int((ran_num)%4 + 2)
    question = f'13. Choose the correct equation(s) for the following description: The total number of the uncharged particles is {var1} more than the number of the positively charged particles.'
    ans = f'N - Z = {var1}'
    options = randomize_options([f'N = {var1}Z', f'2N - Z = {var1}', f'N - 2Z = {var1}', ans], ran_num)
    res = make_question('q13', question, ans, options)
    return res

def q14(ran_num):
    var1 = int((ran_num)%2 + 3)
    question = f'14. Choose the correct equation(s) for the following description: The total number of the uncharged particles is {var1} more than the number of the negatively charged particles.'
    ans = f'N - Z = {var1}'
    options = randomize_options([ans, f'N = {var1}Z', f'2N - Z = {var1}', f'N - 2Z = {var1}'], ran_num)
    res = make_question('q14', question, ans, options)
    return res

def q15(ran_num):
    var1 = (((ran_num%7)+1)/10.0) + 1
    question = '15. Choose the correct equation(s) for the following description: The total number of the charged particles is ' + '{0:.2f}'.format(var1) + ' times higher than the number of uncharged particles.'
    ans = '2Z = ' + '{0:.2f}'.format(var1) + 'N'
    options = randomize_options([ans, 'Z = ' + '{0:.2f}'.format(var1) + 'N', 'P = ' + '{0:.2f}'.format(var1) + 'N', '{0:.2f}'.format(var1) + 'Z = ' + '2N'], ran_num)
    res = make_question('q15', question, ans, options)
    return res

def q16(ran_num):
    variables1 = [['Calcium', 20, 22, 18], ['Sodium', 11, 12, 10], ['Chloride', 17, 20, 18]]
    var1 = variables1[ran_num % len(variables1)]
    ans = (0.1673 * var1[1]) + (0.1675 * var1[2]) + (0.000091 * var1[3])
    question = f'16. {var1[0]} ion contains {var1[1]} protons, {var1[2]} neutrons, and {var1[3]} electrons. Estimate the total mass of this ion in grams.'
    options = randomize_options(['{0:.4f}'.format(ans) + ' x 10^-26 g', '{0:.4f}'.format(ans) + ' x 10^-23 g', '{0:.4f}'.format(ans/1.5) + ' x 10^-23 g', '{0:.4f}'.format(ans/1.5) + ' x 10^-26 g'], ran_num+1)
    ans = '{0:.4f}'.format(ans) + ' x 10^-23 g'
    res = make_question('q16', question, ans, options)
    return res

def q17(ran_num):
    variables1 = [['Sodium', 11, 12, 10], ['Chloride', 17, 20, 18], ['Calcium', 20, 22, 18]]
    var1 = variables1[ran_num % len(variables1)]
    ans = 1.60 * (var1[1] - var1[3])
    question = f'16. {var1[0]} ion contains {var1[1]} protons, {var1[2]} neutrons, and {var1[3]} electrons. Calculate the total charge of this ion in Coulomb.'
    options = randomize_options(['{0:.2f}'.format(ans) + ' x 10^-19 C', '{0:.2f}'.format(ans * -1) + ' x 10^-19 C', '{0:.2f}'.format(ans * 2) + ' x 10^-19 C', '{0:.2f}'.format(ans * -2) + ' x 10^-19 C'], ran_num+3)
    ans = '{0:.2f}'.format(ans) + ' x 10^-19 C'
    res = make_question('q17', question, ans, options)
    return res

def q18(ran_num):
    question = '18. The total number of particles in atom Y is 24. The number of the uncharged particles equals the number of positively charged particles. Calculate the mass number of atom Y.'
    ans = '16'
    options = randomize_options([ans, '24', '8', '12'], ran_num*5)
    res = make_question('q18', question, ans, options)
    return res

def q19(ran_num):
    var1 = (ran_num % 10) + 9
    var2 = ((ran_num * 7)) % 8 + 7
    question = f'19. The total number of particles in atom X is {(var1*2) + var2}. The number of the uncharged particles is {(var1*2) - var2} less than the number of the charged particles. Calculate the mass number of atom X.'
    ans = str(var1 + var2)
    options = randomize_options([str(var1), str(var1 + var2 - 3), ans, str(var1 + var2 - 5)], ran_num+2)
    res = make_question('q19', question, ans, options)
    return res

def q20(ran_num):
    res = make_question('q20', '20.', 'Copper', ['Nickel', 'Chromium', 'Copper', 'Zinc'], 'lc4_q20.jpg')
    return res


def learning_check_4(username):
    seed = (int(username[4:6]) * 100) + int(username[7:])
    random.seed(seed + 89)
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