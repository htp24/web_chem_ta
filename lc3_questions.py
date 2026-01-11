import random
import math
from questions_helpers import randomize_options, make_question

def q1(ran_num):
    mol_num = ((ran_num % 9) + 1) / 10.0
    variables1 = [24.31, 40.08, 137.33, 65.38, 63.55]
    var1 = variables1[ran_num % len(variables1)]
    ans = '{0:.2f}'.format(mol_num*(16.00)) + ' g'
    options = randomize_options([ans, '{0:.2f}'.format(mol_num) + ' g', '{0:.2f}'.format(mol_num*10) + ' g', '{0:.2f}'.format(mol_num*160)+ ' g'], ran_num+2)
    question = '1. Metal X reacts with oxygen gas (O<sub>2</sub>) to produce an oxide (XO). A chemist determines that ' + '{0:.2f}'.format(mol_num*(var1 + 16.0)) + ' g XO can be obtained from ' + '{0:.2f}'.format(mol_num*(var1 + 16.0) - mol_num*(16.00)) + ' gram X and m gram O<sub>2</sub>. Calculate m in grams.'
    res = make_question('q1', question, ans, options)
    return res

def q2(ran_num):
    mol_num = (((ran_num + 3) % 9) + 1) / 10.0
    variables1 = [63.55, 24.31, 40.08, 137.33, 65.38]
    var1 = variables1[ran_num % len(variables1)]
    question = '2. A sample of ' + '{0:.2f}'.format(mol_num*(var1 + 16)) + ' g compound A (XO) contains ' + '{0:.2f}'.format(mol_num * var1) + ' g metal X and m g oxygen (O). Calculate the mass ratio of oxygen (O) and X in the above sample.'
    ans = '{0:.2f}'.format(16.0 / var1)
    options = randomize_options([ans, '{0:.2f}'.format(32.0 / var1), '{0:.2f}'.format(3.20 / var1), '{0:.2f}'.format(1.6 / var1)], ran_num + 1)
    res = make_question('q2', question, ans, options)
    return res

def q3(ran_num):
    mol_num = (((ran_num + 7) % 9) + 1) / 10.0
    variables1 = [65.38, 63.55, 24.31, 40.08, 137.33]
    var1 = variables1[ran_num % len(variables1)]
    var2 = ran_num / 100000
    question = '3. A sample of ' + '{0:.2f}'.format(mol_num*(var1 + 16)) + ' g compound A (XO) contains ' + '{0:.2f}'.format(mol_num * var1) + ' g metal X and m g oxygen (O). Calculate the mass percentage of oxygen (O) in ' + '{0:.2f}'.format(var2) + ' g compound A (XO).'
    ans = '{0:.2f}'.format(1600.0 / (16.0 + var1)) + ' %'
    options = randomize_options([ans, '{0:.2f}'.format(3200.0 / (16.0 + var1)) + ' %', '{0:.2f}'.format(1600.0 / (32.0 + var1)) + ' %', '69.00 %'], ran_num + 4)
    res = make_question('q3', question, ans, options)
    return res

def q4(ran_num):
    mol_num = (((ran_num + 7) % 9) + 1) / 10.0
    variables1 = [137.33, 65.38, 63.55, 24.31, 40.08]
    var1 = variables1[ran_num % len(variables1)]
    question = '4. A sample of ' + '{0:.2f}'.format(mol_num*(var1 + 16)) + ' g compound A (XO) contains ' + '{0:.2f}'.format(mol_num * var1) + ' g metal X and m g oxygen (O). If the mass of compound A (XO) changes:<br>&nbsp;&nbsp;&nbsp;&nbsp;- Statement 1: The mass ratio of oxygen (O) and X in the sample would also changes.<br>&nbsp;&nbsp;&nbsp;&nbsp;- Statement 2: The mass percentage of oxygen (O) in compound (A) would also changes.'
    options = ['Both statements are correct', 'Statement 1 is correct, statement 2 is incorrect', 'Statement 1 is incorrect, statement 2 is correct', 'Both statements are incorrect']
    res = make_question('q4', question, 'Both statements are incorrect', options)
    return res

def q5(ran_num):
    question = '5. What is the ratio of the mass percentage of oxygen (O) in 1.39 g zinc oxide (ZnO) and 13.9 g zinc oxide (ZnO)?'
    options = randomize_options(['1:10', '10:1', '1:1', '16:139'], ran_num)
    res = make_question('q5', question, '1:1', options)
    return res

def q6(ran_num):
    mol_num = (((ran_num + 6) % 9) + 1) / 10.0
    variables1 = [40.08, 137.33, 65.38, 63.55, 24.31]
    var1 = variables1[ran_num % len(variables1)]
    var2 = (ran_num%100)
    if var2 < 10:
        var2 += 35
    question = '3. A sample of ' + '{0:.2f}'.format(mol_num*(var1 + 16)) + ' g compound A (XO) contains ' + '{0:.2f}'.format(mol_num * var1) + ' g metal X and m g oxygen (O). Calculate the mass of X in ' + '{0:.2f}'.format(var2) + ' g compound A (XO).'
    ans = '{0:.2f}'.format((var2*var1)/(var1 + 16.0)) + ' g'
    options = randomize_options([ans, '{0:.2f}'.format(var1/(var1 + 16.0)) + ' g', '{0:.2f}'.format(((var1*var2)/(var1 + 16.0)) + 3.57) + ' g', '{0:.2f}'.format(((var2*var1)/(var1 + 16.0)) + 6.63) + ' g'], ran_num)
    res = make_question('q6', question, ans, options)
    return res

def q7(ran_num):
    var1 = (ran_num % 5) + 1
    question = '7. Zinc metal (Zn) reacts with yellow crystal of sulfur (S) to produce a white powder of zinc sulfide (ZnS). A chemist determines that 6.54 g of zinc (Zn) reacts with 3.21 g of sulfur (S). How many grams of zinc sulfide (ZnS) could be produced from ' + '{0:.2f}'.format(var1*13.9) + ' g of sulfur (S)?'
    ans = '{0:.2f}'.format(var1*42.2) + ' g'
    options = randomize_options(['{0:.2f}'.format(var1*55.0) + ' g', ans, '{0:.2f}'.format(var1*5.50) + ' g', '{0:.2f}'.format(var1*20.7) + ' g'], ran_num+3)
    res = make_question('q7', question, ans, options)
    return res

def q8(ran_num):
    question = '8. Two samples of different compounds of nitrogen (N) and oxygen (O) have the following compositions:<br>Sample A: 4.402 g A contains 2.802 g nitrogen (N)<br>Sample B : 4.601 g B contains 1.401 g nitrogen (N)<br>What is the mass ratio of oxygen in the two compounds for a fixed amount of nitrogen (A:B)?'
    options = randomize_options(['4:5', '1:4', '4:1', '5:4'], ran_num+8)
    res = make_question('q8', question, '1:4', options)
    return res

def q9(ran_num):
    question = '9. Two samples of different compounds of nitrogen (N) and oxygen (O) have the following compositions:<br>Sample A: 4.402 g A contains 2.802 g nitrogen (N)<br>Sample B : 4.601 g B contains 3.200 g oxygen (O)<br>What is the mass ratio of oxygen in the two compounds for a fixed amount of nitrogen (A:B)?'
    options = randomize_options(['4:1', '4:5', '1:4', '5:4'], ran_num+3)
    res = make_question('q9', question, '1:4', options)
    return res

def q10(ran_num):
    mol_num = (((ran_num + 7) % 9) + 1) / 10.0
    variables1 = [40.08, 137.33, 65.38, 63.55, 24.31]
    var1 = variables1[ran_num % len(variables1)]
    question = '10. Metal X reacts with hydrochloric acid (HCl) to produce a salt (XCl<sub>2</sub>) and hydrogen gas (H<sub>2</sub>). A chemist mixes ' + '{0:.2f}'.format(mol_num*var1) + ' g X with ' + '{0:.2f}'.format(mol_num*73.0) + ' g HCl, the reaction is complete. Calculate the mass of XCl<sub>2</sub> in grams if the mass of XCl<sub>2</sub> is ' + '{0:.2f}'.format((var1 + 71)/(2.0)) + ' times higher than the mass of H<sub>2</sub>.'
    ans = '{0:.2f}'.format(mol_num*(var1 + 71)) + ' g'
    options = randomize_options(['{0:.2f}'.format(mol_num*2*(var1 + 71)) + ' g', ans, '{0:.2f}'.format(mol_num*(var1 + 73)) + ' g', '{0:.2f}'.format(mol_num*(var1 + 73)/2.0) + ' g'], ran_num+1)
    res = make_question('q10', question, ans, options)
    return res

def learning_check_3(username):
    seed = (int(username[4:6]) * 100) + int(username[7:])
    random.seed(seed + 5)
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
