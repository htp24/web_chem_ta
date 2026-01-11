import random
import math
from questions_helpers import randomize_options, make_question

def truncate(f, n):
    return math.floor(f * 10 ** n) / 10 ** n

def q1(ran_num):
    question = '1. Measure the length of the stick.'
    options = randomize_options(["11.4 in", "11.4 cm", "11.45 cm", "11.6 cm"], ran_num)
    res = make_question('q1', question, "11.4 cm", options, "lc2_q1.jpg")
    return res

def q2(ran_num):
    question = '2. Measure the length of the stick.'
    options = randomize_options(["11.4 cm", "11.45 cm", "11.455 cm", "11.5 cm"], ran_num)
    res = make_question('q2', question, "11.45 cm", options, "lc2_q2.jpg")
    return res

def q3(ran_num):
    variables = ran_num//100000
    variables2 = [0.04, 0.05, 0.06]
    variables3 = [0.01, 0.02]
    var2 = variables2[ran_num % len(variables2)]
    var3 = variables3[ran_num % len(variables3)]
    placeholder = (variables / 10) + var2
    question = '3. A student measured the mass of a metal object thrice and the data as following: ' + str(placeholder) + ' g, ' + str('{0:.2f}'.format(placeholder + var3)) + ' g, ' + str('{0:.2f}'.format(placeholder - var3)) + ' g. The certain digits are:'
    options = randomize_options([str(int(placeholder)), str(truncate(placeholder, 1)), str(truncate(placeholder, 2))], ran_num)
    res = make_question('q3', question, str(truncate(placeholder, 1)), options)
    return res

def q4(ran_num):
    var = ((ran_num // 100000) / 10.0) + 6.7
    question = '4. An expected outcome for the amount of sugar in an experiment is ' + '{0:.2f}'.format(var) + ' g sugar. Describe the following data sets as accurate and/or precise: ' + '{0:.2f}'.format(var - 5.5) + ', ' + '{0:.2f}'.format(var) + ', ' + '{0:.2f}'.format(var + 5.5)
    options = ['Precise, Accurate', 'Precise, Not Accurate', 'Not Precise, Accurate', 'Not Precise, Not Accurate']
    res = make_question('q4', question, 'Not Precise, Accurate', options)
    return res

def q5(ran_num):
    #TODO: fix this so it's 3 sf FOR SURE
    seed = ran_num
    random.seed(seed)
    var = int(random.random() * 1000)
    if var%10 == 0:
        var += 3
    question = '5. How many significant figures are there in the following measurement: ' + str(var) + ' g'
    res = make_question('q5', question, 'three', ['one', 'two', 'three', 'four'])
    return res

def q6(ran_num):
    variables = ['0.025', '0.034', '0.069', '0.052', '0.088', '0.093']
    var = variables[ran_num % len(variables)]
    question = '6. How many significant figures are there in the following measurement: ' + var + ' g'
    res = make_question('q6', question, 'two', ['one', 'two', 'three', 'four'])
    return res

def q7(ran_num):
    variables = ['0.903', '0.205', '0.304', '0.609', '0.502', '0.808']
    var = variables[ran_num % len(variables)]
    question = '7. How many significant figures are there in the following measurement: ' + var + ' g'
    res = make_question('q7', question, 'three', ['one', 'two', 'three', 'four'])
    return res

def q8(ran_num):
    variables = ['0.8080', '0.9030', '0.2050', '0.3040', '0.6090', '0.5020']
    var = variables[ran_num % len(variables)]
    question = '8. How many significant figures are there in the following measurement: ' + var + ' g'
    res = make_question('q8', question, 'four', ['one', 'two', 'three', 'four'])
    return res

def q9(ran_num):
    variables = ['520', '880', '930', '250', '340', '690']
    var = variables[ran_num % len(variables)]
    question = '9. How many significant figures are there in the following measurement: ' + var + ' g'
    res = make_question('q9', question, 'two', ['one', 'two', 'three', 'four'])
    return res

def q10(ran_num):
    variables = ['690.', '520.', '880.', '930.', '250.', '340.']
    var = variables[ran_num % len(variables)]
    question = '10. How many significant figures are there in the following measurement: ' + var + ' g'
    res = make_question('q10', question, 'three', ['one', 'two', 'three', 'four'])
    return res

def q11(ran_num):
    variables1 = ['3.40', '6.90', '5.20', '8.80', '9.30', '2.50']
    var1 = variables1[ran_num % len(variables1)]
    variables2 = ['1', '2', '3', '4']
    var2= variables2[ran_num % len(variables2)]
    question = '11. How many significant figures are there in the following measurement: ' + var1 + ' x 10<sup>' + var2 + '</sup> g'
    res = make_question('q11', question, 'three', ['one', 'two', 'three', 'four'])
    return res

def q12(ran_num):
    question = '12. Perform the calculation with the correct significant figures: 9.15 - 3.1'
    res = make_question('q12', question, '6.1', ['6', '6.0', '6.1', '6.05'])
    return res

def q13(ran_num):
    question = '13. Perform the calculation with the correct significant figures: 9.15 - 3.1 + 0.2'
    options = randomize_options(['6', '6.2', '6.25', '6.3'], ran_num)
    res = make_question('q13', question, '6.3', options)
    return res

def q14(ran_num):
    var1 = ((ran_num%9) + 1.0) / 10.0
    variables2 = [8.5, 6.5, 7.5, 5.5]
    var2 = variables2[ran_num % len(variables2)]
    question = '14. Perform the calculation with the correct significant figures: ' + '{0:.2f}'.format(var2) + ' x ' + '{0:.1f}'.format(var1)
    var3 = var2*var1
    answer = str(round(var3))
    options = randomize_options(['{0:.2f}'.format(var3), answer, '{0:.1f}'.format(var3), '{0:.3f}'.format(var3)], ran_num)
    res = make_question('q14', question, answer, options)
    return res

def q15(ran_num):
    question = '15. Perform the calculation with the correct significant figures: 9.24 x 0.11 - 0.125'
    options = randomize_options(['0.8914', '0.891', '0.89', '0.9'], ran_num)
    res = make_question('q15', question, '0.9', options)
    return res

def q16(ran_num):
    question = '16. The length of an object is 0.9030 inches. Determine this length in centimeters with the correct number of significant figures.'
    options = randomize_options(['2.3 cm', '2.29 cm', '2.294 cm', '2.2936 cm'], ran_num)
    res = make_question('q16', question, '2.294 cm', options)
    return res

def q17(ran_num):
    question = '17. The ortho-xylene and water are mixed in a container as following picture. The density of ortho-xylene and water are 0.897 g/mL and 1.00 g/mL. What is the solvent A in the following picture?'
    res = make_question('q17', question, 'ortho-xylene', ['ortho-xylene', 'water'], 'lc2_q17.jpg')
    return res

def q18(ran_num):
    options = ['The densities of A and B are equal', 'The density of A is higher than the density of B', 'The density of A is lower than the density of B']
    res = make_question('q18', '18. Compare the densities of A and B in the following picture:', 'The density of A is lower than the density of B', options, 'lc2_q18.jpg')
    return res

def q19(ran_num):
    variables1 = [0.3, 0.5, 0.7, 0.9]
    ratio_A = variables1[ran_num % len(variables1)]
    total_volume = ran_num//10000
    density_A = ((ran_num%100) / 10.0) + 0.7
    density_B = ((ran_num%48) / 10.0) - 0.5
    if density_A == density_B:
        density_A += 0.7
    total_mass = total_volume*((density_A*ratio_A) + density_B*(1-ratio_A))
    question = '19. A ' + '{0:.2f}'.format(total_volume) + ' ml mixture of solvent A and B has a mass of ' + '{0:.2f}'.format(total_mass) + ' g. The density of A and B is ' +'{0:.2f}'.format(density_A) + ' g/ml and ' + '{0:.2f}'.format(density_B) + ' g/ml, respectively. The volume of solvent A is:'
    answer = '{0:.2f}'.format(total_volume*ratio_A)
    options = []
    for var in variables1:
        options.append('{0:.2f}'.format(var*total_volume))
    options = randomize_options(options, ran_num)
    res = make_question('q19', question, answer, options)
    return res

def q20(ran_num):
    res = make_question('q20', '20.', 'D', ['A', 'B', 'C', 'D'], 'lc2_q20.jpg')
    return res

def learning_check_2(username):
    seed = (int(username[4:6]) * 100) + int(username[7:])
    random.seed(seed*2)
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
