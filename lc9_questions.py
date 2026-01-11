import random
import math
from questions_helpers import randomize_options, make_question

avo_num = '6.02 x 10^23'

def q1(ran_num):
    random.seed(ran_num)
    vars1 = [['KNO<sub>3</sub>', 'potassium nitrate', 101.10], ['Cu(NO<sub>3</sub>)<sub>2</sub>', 'copper (II) nitrate', 187.56], ['CaCl<sub>2</sub>', 'calcium chloride', 110.98], ['AlCl<sub>3</sub>', 'aluminum chloride', 133.34], ['NaF', 'sodium fluoride', 41.99], ['CaCO<sub>3</sub>', 'calcium carbonate', 100.09]]
    var1 = random.choice(vars1)
    vars2 = [1, -1]
    var2 = random.choice(vars2)
    var3 = random.randint(4, 7)
    ans = '{0:.2f}'.format(var1[2]) + ' amu'
    options = randomize_options([ans, '{0:.2f}'.format(var1[2] + (var2*var3)) + ' amu', '{0:.2f}'.format(var1[2] + (var2*var3)) + ' g/mol', '{0:.2f}'.format(var1[2]) + ' g/mol'], ran_num+1)
    question = f'1. Calculate the formula weight of {var1[1]}, {var1[0]}'
    res = make_question('q1', question, ans, options)
    return res

def q2(ran_num):
    random.seed(ran_num+1)
    vars1 = [['KNO<sub>3</sub>', 'potassium nitrate', 101.10], ['Cu(NO<sub>3</sub>)<sub>2</sub>', 'copper (II) nitrate', 187.56], ['CaCl<sub>2</sub>', 'calcium chloride', 110.98], ['AlCl<sub>3</sub>', 'aluminum chloride', 133.34], ['NaF', 'sodium fluoride', 41.99], ['CaCO<sub>3</sub>', 'calcium carbonate', 100.09]]
    var1 = random.choice(vars1)
    vars2 = [1, -1]
    var2 = random.choice(vars2)
    var3 = random.randint(5, 9)
    ans = '{0:.2f}'.format(var1[2]) + ' g/mol'
    options = randomize_options([ans, '{0:.2f}'.format(var1[2] + (var2*var3)) + ' amu', '{0:.2f}'.format(var1[2] + (var2*var3)) + ' g/mol', '{0:.2f}'.format(var1[2]) + ' amu'], ran_num+2)
    question = f'2. Calculate the molar mass of {var1[1]}, {var1[0]}'
    res = make_question('q2', question, ans, options)
    return res

def q3(ran_num):
    question = '3. Calculate the molar mass of aluminum sulfate octadecahydrate, Al<sub>2</sub>(SO<sub>4</sub>)<sub>3</sub>.18H<sub>2</sub>O'
    res = make_question('q3', question, '666.5 g/mol', ['342.14 amu', '342.14 g/mol', '360.16 g/mol', '666.5 g/mol'])
    return res

def q4(ran_num):
    random.seed(ran_num*2)
    vars1 = [['KNO<sub>3</sub>', 'potassium nitrate', 101.10], ['Cu(NO<sub>3</sub>)<sub>2</sub>', 'copper (II) nitrate', 187.56], ['CaCl<sub>2</sub>', 'calcium chloride', 110.98], ['AlCl<sub>3</sub>', 'aluminum chloride', 133.34], ['NaF', 'sodium fluoride', 41.99], ['CaCO<sub>3</sub>', 'calcium carbonate', 100.09]]
    var1 = random.choice(vars1)
    vars2 = [1, -1]
    var2 = random.choice(vars2)
    var3 = random.randint(3, 5)
    ans = '{0:.2f}'.format(var1[2]) + ' g'
    options = randomize_options([ans, '{0:.2f}'.format(var1[2] + (var2*var3)) + ' g', '{0:.2f}'.format(var1[2] + (var2*var3)) + ' g/mol', '{0:.2f}'.format(var1[2] + (var2*var3)) + ' amu'], ran_num+2)
    question = f'4. Calculate the mass of 1.0000 mol of {var1[1]}, {var1[0]}'
    res = make_question('q4', question, ans, options)
    return res

def q5(ran_num):
    random.seed(ran_num*3)
    vars1 = [['KNO<sub>3</sub>', 'potassium nitrate', 101.10], ['Cu(NO<sub>3</sub>)<sub>2</sub>', 'copper (II) nitrate', 187.56], ['CaCl<sub>2</sub>', 'calcium chloride', 110.98], ['AlCl<sub>3</sub>', 'aluminum chloride', 133.34], ['NaF', 'sodium fluoride', 41.99], ['CaCO<sub>3</sub>', 'calcium carbonate', 100.09]]
    var1 = random.choice(vars1)
    vars2 = [1, -1]
    var2 = random.choice(vars2)
    var3 = random.randint(3, 5)
    ans = '{0:.2f}'.format(var1[2] * 0.1 * var3) + ' g'
    options = randomize_options([ans, '{0:.2f}'.format(var1[2]) + ' g', '{0:.2f}'.format(var1[2] + (var2*var3)) + ' g/mol', '{0:.2f}'.format(var1[2] + (var2*var3)) + ' amu'], ran_num+2)
    question = f'5. Calculate the mass of {"{0:.4f}".format(var3 * 0.1)} mol of {var1[1]}, {var1[0]}'
    res = make_question('q5', question, ans, options)
    return res

def q6(ran_num):
    question = '6. How many nitrogen molecules is in 1 mole of nitrogen molecule?'
    res = make_question('q6', question, avo_num + ' molecules', [avo_num + ' molecules', '2 x ' + avo_num + ' molecules', '0.2 x ' + avo_num + ' molecules', '0.5 x ' + avo_num + ' molecules'])
    return res

def q7(ran_num):
    question = '7. How many nitrogen atoms is in 1 mole of nitrogen molecule?'
    res = make_question('q7', question,'2 x ' + avo_num + ' molecules', [avo_num + ' molecules', '2 x ' + avo_num + ' molecules', '0.2 x ' + avo_num + ' molecules', '0.5 x ' + avo_num + ' molecules'])
    return res

def q8(ran_num):
    question = '8. How many nitrogen atoms is in 0.1 mole of nitrogen molecule?'
    res = make_question('q8', question, '0.2 x ' + avo_num + ' molecules', [avo_num + ' molecules', '2 x ' + avo_num + ' molecules', '0.2 x ' + avo_num + ' molecules', '0.5 x ' + avo_num + ' molecules'])
    return res

def q9(ran_num):
    question = '9. A sample of FeCl<sub>2</sub> contains 6.02 x 10<sup>21</sup> formula units.<br>Calculate the mole number of this sample.'
    res = make_question('q9', question, '0.0100 mol', ['1.00 mol', '0.100 mol', '0.0100 mol', '0.00100 mol'])
    return res

def q10(ran_num):
    question = '10. A sample of FeCl<sub>2</sub> contains 6.02 x 10<sup>21</sup> formula units.<br>How many chlorine ions are there in this sample.'
    res = make_question('q10', question, '2 x 6.02 x 10^21 ions', ['6.02 x 10^21 ions', '2 x 6.02 x 10^21 ions', '6.02 x 10^23 ions', '2 x 6.02 x 10^23 ions'])
    return res

def q11(ran_num):
    question = '11. A sample of FeCl<sub>2</sub> contains 6.02 x 10<sup>21</sup> formula units.<br>How many cations are there in this sample.'
    res = make_question('q11', question, '6.02 x 10^21 ions', ['6.02 x 10^21 ions', '2 x 6.02 x 10^21 ions', '6.02 x 10^23 ions', '2 x 6.02 x 10^23 ions'])
    return res

def q12(ran_num):
    question = '12. How many Na<sup>+</sup> ions are there in 0.2 mol of Na<sub>2</sub>CO<sub>3</sub>?'
    res = make_question('q12', question, '0.4 x ' + avo_num + ' ions', ['0.1 x ' + avo_num + ' ions', '0.2 x ' + avo_num + ' ions', '0.4 x ' + avo_num + ' ions', '2 x ' + avo_num + ' ions'])
    return res

def q13(ran_num):
    question = '13. How many anions are there in 0.2 mol of Na<sub>2</sub>CO<sub>3</sub>?'
    res = make_question('q13', question, '0.2 x ' + avo_num + ' ions', ['0.1 x ' + avo_num + ' ions', '0.2 x ' + avo_num + ' ions', '0.4 x ' + avo_num + ' ions', '0.6 x ' + avo_num + ' ions'])
    return res

def q14(ran_num):
    question = '14. How many ions are there in 0.2 mol of Na<sub>2</sub>CO<sub>3</sub>?'
    res = make_question('q14', question, '0.6 x ' + avo_num + ' ions', ['0.2 x ' + avo_num + ' ions','0.3 x ' + avo_num + ' ions', '0.6 x ' + avo_num + ' ions', '1.2 x ' + avo_num + ' ions'])
    return res

def q15(ran_num):
    question = '15. What is the mass in grams of two bromine atom?'
    res = make_question('q15', question, '2.65 x 10^-22 g', ['1.33 x 10^-22 g', '2.65 x 10^-22 g', '79.90 g', '159.8 g'])
    return res

def q16(ran_num):
    question = '16. What is the mass in amu of two bromine atom?'
    res = make_question('q16', question, '159.8 amu', ['1.33 x 10^-22 amu', '2.65 x 10^-22 amu', '79.90 amu', '159.8 amu'])
    return res

def q17(ran_num):
    question = '17. What is the molar mass of chlorine gas?'
    res = make_question('q17', question, '70.90 g/mol', ['35.45 g/mol', '70.90 g/mol', '5.889 x 10^-23 g/mol', '1.178 x 10^-22 g/mol'])
    return res

def q18(ran_num):
    question = '18. A sample of FeCl<sub>2</sub> contains 6.02 x 10<sup>21</sup> formula units.<br>Calculate the mass of this sample.'
    res = make_question('q18', question, '1.27 g', ['9.13 g', '0.913 g', '12.7 g', '1.27 g'])
    return res

def q19(ran_num):
    question = '19. How many Cl<sup>-</sup> ions are there in 1.622 g FeCl<sub>3</sub>?'
    res = make_question('q19', question, '3 x 6.02 x 10^21 ions', ['3 x 6.02 x 10^21 ions', '6.02 x 10^21 ions', '6.02 x 10^23 ions', '6.02 x 10^-21 ions'])
    return res

def q20(ran_num):
    question = '20. How many carbon atoms are there in 4.608 g of ethanol, C<sub>2</sub>H<sub>6</sub>O?'
    res = make_question('q20', question, '0.2000 x 6.02 x 10^23 atoms', ['0.1000 x 6.02 x 10^23 atoms', '0.2000 x 6.02 x 10^23 atoms', '6.02 x 10^23 atoms', '2 x 6.02 x 10^23 atoms'])
    return res


def learning_check_9(username):
    seed = (int(username[4:6]) * 117) + int(username[7:])
    random.seed(seed*377)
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