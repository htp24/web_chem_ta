import random
import math
from questions_helpers import randomize_options, make_question

def q1(ran_num):
    random.seed(ran_num)
    vars1 = [['2 Fe (s) + 3 Cl<sub>2</sub> (g) &rarr; 2 FeCl<sub>3</sub> (s)', 'chlorine gas', 'iron', 1.5], ['N<sub>2</sub> (g) + 3 H<sub>2</sub> (g) &rarr; 2 NH<sub>3</sub> (g)', 'hydrogen gas', 'nitrogen gas', 3.0]]
    var1 = random.choice(vars1)
    var2 = random.randint(1, 3) * 0.1
    question = f'1. Consider the following reaction: {var1[0]}<br>Theoretically, how many moles of {var1[1]} are required to react with {"{0:.2f}".format(var2)} mol of {var1[2]}?'
    ans = '{0:.2f}'.format(var1[3] * var2) + ' mol'
    options = randomize_options([ans, '{0:.2f}'.format(var2) + ' mol', '{0:.2f}'.format(2 * var2) + ' mol', '{0:.2f}'.format(4 * var2) + ' mol'], ran_num+1)
    res = make_question('q1', question, ans, options)
    return res

def q2(ran_num):
    random.seed(ran_num+3)
    var1 = random.randint(2, 4) * 0.1
    question = f'2. Consider the following reaction: Fe (s) + HCl (aq) &rarr; FeCl<sub>2</sub> (aq) + H<sub>2</sub> (g)<br>Theoretically, how many moles of hydrochloric acid are required to react with {"{0:.2f}".format(var1)} mol of iron?'
    ans = "{0:.2f}".format(var1 * 2.0) + ' mol'
    options = randomize_options([ans, "{0:.2f}".format(var1) + ' mol', "{0:.2f}".format(var1 / 2.0) + ' mol', "{0:.2f}".format(var1 * 1.5) + ' mol'], ran_num*3)
    res = make_question('q2', question, ans, options)
    return res

def q3(ran_num):
    random.seed(ran_num*3)
    vars1 = [['Al (s) + Cu(NO<sub>3</sub>)<sub>2</sub> (aq) &rarr; Al(NO<sub>3</sub>)<sub>3</sub> (aq) + Cu (s)', 'aluminum', 'copper (II) nitrate', 'copper solid', 26.98, 63.55, 1.5], ['N<sub>2</sub> (g) + H<sub>2</sub> (g) &rarr; NH<sub>3</sub> (g)', 'nitrogen gas', 'hydrogen gas', 'ammonia', 28.01, 17.03, 2.0], ['CaO (aq) + CO<sub>2</sub> (g) &rarr; CaCO<sub>3</sub> (s)', 'calcium oxide', 'carbon dioxide', 'calcium carbonate', 56.08, 100.09, 1.0], ['AgNO<sub>3</sub> (aq) + HCl (aq) &rarr; AgCl (s) + HNO<sub>3</sub> (aq)', 'silver nitrate', 'hydrochloric acid', 'silver chloride', 169.87, 143.32, 1.0], ['Fe (s) + Cl<sub>2</sub> (g) &rarr; FeCl<sub>3</sub> (s)', 'iron', 'chlorine gas', 'iron (III) chloride', 55.85, 162.20, 1.0]]
    var1 = random.choice(vars1)
    mol_num = random.randint(2, 6) / 10.0
    var2 = mol_num * var1[4]
    question = f'3. Consider the following reaction: {var1[0]}<br>{"{0:.2f}".format(var2)} g of {var1[1]} reacts with an excess amount of {var1[2]}, and the reaction is complete. Calculate the mass of {var1[3]} formed.'
    ans = '{0:.2f}'.format(mol_num * var1[5] * var1[6]) + ' g'
    options = randomize_options(['{0:.2f}'.format(mol_num * var1[5]) + ' g', '{0:.2f}'.format(mol_num * var1[5] * 1.5) + ' g', '{0:.2f}'.format(mol_num * var1[5] * 2.0) + ' g', '{0:.2f}'.format(mol_num * var1[5] * 3.0) + ' g'], ran_num)
    res = make_question('q3', question, ans, options)
    return res

def q4(ran_num):
    random.seed(ran_num*7)
    vars1 = [['Cu(NO<sub>3</sub>)<sub>2</sub> (aq) + Al (s) &rarr; Al(NO<sub>3</sub>)<sub>3</sub> (aq) + Cu (s)', 'copper (II) nitrate', 'aluminum', 'copper solid', 187.56, 26.98, 63.55, 1.0], ['N<sub>2</sub> (g) + H<sub>2</sub> (g) &rarr; NH<sub>3</sub> (g)', 'nitrogen gas', 'hydrogen gas', 'ammonia', 28.01, 2.02, 17.03, 0.66666666], ['CaO (aq) + CO<sub>2</sub> (g) &rarr; CaCO<sub>3</sub> (s)', 'calcium oxide', 'carbon dioxide', 'calcium carbonate', 56.08, 44.01, 100.09, 1.0], ['AgNO<sub>3</sub> (aq) + HCl (aq) &rarr; AgCl (s) + HNO<sub>3</sub> (aq)', 'silver nitrate', 'hydrochloric acid', 'silver chloride', 169.87, 36.46, 143.32, 1.0], ['Fe (s) + Cl<sub>2</sub> (g) &rarr; FeCl<sub>3</sub> (s)', 'iron', 'chlorine gas', 'iron (III) chloride', 55.85, 70.91, 162.20, 0.66666666]]
    var1 = random.choice(vars1)
    mol_num = random.randint(4, 8) / 10.0
    var2 = mol_num * var1[4]
    var3 = mol_num * var1[5]
    question = f'4. Consider the following reaction: {var1[0]}<br>{"{0:.2f}".format(var2)} g of {var1[1]} reacts with {"{0:.2f}".format(var3)} g of {var1[2]}, and the reaction is complete. Calculate the mass of {var1[3]} formed.'
    ans = '{0:.2f}'.format(mol_num * var1[7] * var1[6]) + ' g'
    options = randomize_options(['{0:.2f}'.format(mol_num * var1[6]) + ' g', '{0:.2f}'.format(mol_num * var1[6] * 1.5) + ' g', '{0:.2f}'.format(mol_num * var1[6] * 2.0) + ' g', '{0:.2f}'.format(mol_num * var1[6] * 0.66666666) + ' g'], ran_num-3)
    res = make_question('q4', question, ans, options)
    return res

def q5(ran_num):
    random.seed(ran_num)
    vars1 = [['Al (s) + Cu(NO<sub>3</sub>)<sub>2</sub> (aq) &rarr; Al(NO<sub>3</sub>)<sub>3</sub> (aq) + Cu (s)', 'aluminum', 'copper (II) nitrate', 'copper solid', 26.98, 187.56, 63.55, 0.66666666, 1.5], ['N<sub>2</sub> (g) + H<sub>2</sub> (g) &rarr; NH<sub>3</sub> (g)', 'nitrogen gas', 'hydrogen gas', 'ammonia', 28.01, 2.02, 17.03, 0.66666666, 3.0], ['CaO (aq) + CO<sub>2</sub> (g) &rarr; CaCO<sub>3</sub> (s)', 'calcium oxide', 'carbon dioxide', 'calcium carbonate', 56.08, 44.01, 100.09, 1.0, 1.0], ['AgNO<sub>3</sub> (aq) + HCl (aq) &rarr; AgCl (s) + HNO<sub>3</sub> (aq)', 'silver nitrate', 'hydrochloric acid', 'silver chloride', 169.87, 36.46, 143.32, 1.0, 1.0], ['Fe (s) + Cl<sub>2</sub> (g) &rarr; FeCl<sub>3</sub> (s)', 'iron', 'chlorine gas', 'iron (III) chloride', 55.85, 70.91, 162.20, 0.66666666, 3.0]]
    var1 = random.choice(vars1)
    mol_num = random.randint(5, 9) / 10.0
    var2 = mol_num * var1[4]
    var3 = mol_num * var1[5] * var1[8]
    question = f'5. Consider the following reaction: {var1[0]}<br>{"{0:.2f}".format(var2)} g of {var1[1]} reacts with {"{0:.2f}".format(var3)} g of {var1[2]}, and the reaction is complete. Calculate the mass of {var1[3]} formed.'
    ans = '{0:.2f}'.format(mol_num * var1[7] * var1[6] * var1[8]) + ' g'
    options = randomize_options(['{0:.2f}'.format(mol_num * var1[8] * var1[6]) + ' g', '{0:.2f}'.format(mol_num* var1[8] * var1[6] * 1.5) + ' g', '{0:.2f}'.format(mol_num * var1[8] * var1[6] * 2.0) + ' g', '{0:.2f}'.format(mol_num * var1[8] * var1[6] * 0.66666666) + ' g'], ran_num+3)
    res = make_question('q5', question, ans, options)
    return res

def q6(ran_num):
    random.seed(ran_num-3)
    vars1 = [['Al (s) + Cu(NO<sub>3</sub>)<sub>2</sub> (aq) &rarr; Al(NO<sub>3</sub>)<sub>3</sub> (aq) + Cu (s)', 'aluminum', 'copper (II) nitrate', 'copper solid', 26.98, 187.56, 63.55, 1.5], ['N<sub>2</sub> (g) + H<sub>2</sub> (g) &rarr; NH<sub>3</sub> (g)', 'nitrogen gas', 'hydrogen gas', 'ammonia', 28.01, 2.02, 17.03, 2.0], ['CaO (aq) + CO<sub>2</sub> (g) &rarr; CaCO<sub>3</sub> (s)', 'calcium oxide', 'carbon dioxide', 'calcium carbonate', 56.08, 44.01, 100.09, 1.0], ['AgNO<sub>3</sub> (aq) + HCl (aq) &rarr; AgCl (s) + HNO<sub>3</sub> (aq)', 'silver nitrate', 'hydrochloric acid', 'silver chloride', 169.87, 36.46, 143.32, 1.0], ['Fe (s) + Cl<sub>2</sub> (g) &rarr; FeCl<sub>3</sub> (s)', 'iron', 'chlorine gas', 'iron (III) chloride', 55.85, 70.91, 162.20, 1.0]]
    var1 = random.choice(vars1)
    mol_num = random.randint(3, 6) / 100.0
    var2 = mol_num * var1[4]
    var3 = mol_num * var1[5] * 4.0
    question = f'6. Consider the following reaction: {var1[0]}<br>{"{0:.2f}".format(var2)} g of {var1[1]} reacts with {"{0:.2f}".format(var3)} g of {var1[2]}, and the reaction is complete. Calculate the mass of {var1[3]} formed.'
    ans = '{0:.2f}'.format(mol_num * var1[7] * var1[6]) + ' g'
    options = randomize_options(['{0:.2f}'.format(mol_num * var1[6]) + ' g', '{0:.2f}'.format(mol_num * var1[6] * 1.5) + ' g', '{0:.2f}'.format(mol_num * var1[6] * 2.0) + ' g', '{0:.2f}'.format(mol_num * var1[6] * 3.0) + ' g'], ran_num)
    res = make_question('q6', question, ans, options)
    return res

def q7(ran_num):
    random.seed(ran_num+2)
    vars1 = [['Al (s) + Cu(NO<sub>3</sub>)<sub>2</sub> (aq) &rarr; Al(NO<sub>3</sub>)<sub>3</sub> (aq) + Cu (s)', 'aluminum', 'copper (II) nitrate', 'copper solid', 187.56, 63.55, 1.0], ['N<sub>2</sub> (g) + H<sub>2</sub> (g) &rarr; NH<sub>3</sub> (g)', 'nitrogen gas', 'hydrogen gas', 'ammonia', 2.02, 17.03, 1.5], ['CaO (aq) + CO<sub>2</sub> (g) &rarr; CaCO<sub>3</sub> (s)', 'calcium oxide', 'carbon dioxide', 'calcium carbonate', 44.01, 100.09, 1.0], ['AgNO<sub>3</sub> (aq) + HCl (aq) &rarr; AgCl (s) + HNO<sub>3</sub> (aq)', 'silver nitrate', 'hydrochloric acid', 'silver chloride', 36.46, 143.32, 1.0], ['Fe (s) + Cl<sub>2</sub> (g) &rarr; FeCl<sub>3</sub> (s)', 'iron', 'chlorine gas', 'iron (III) chloride', 70.91, 162.20, 1.5]]
    var1 = random.choice(vars1)
    mol_num = random.randint(2, 9) / 10.0
    var2 = mol_num * var1[5]
    question = f'7. Consider the following reaction: {var1[0]}<br>{var1[1]} reacts with an excess amount of {var1[2]}, and the reaction is complete. Calculate the mass of {var1[2]} used if {"{0:.2f}".format(var2)} g of {var1[3]} is generated.'
    ans = '{0:.2f}'.format(mol_num * var1[4] * var1[6]) + ' g'
    options = randomize_options(['{0:.2f}'.format(mol_num * var1[4]) + ' g', '{0:.2f}'.format(mol_num * var1[4] * 1.5) + ' g', '{0:.2f}'.format(mol_num * var1[5] * 2.0) + ' g', '{0:.2f}'.format(mol_num * var1[5] * 0.5) + ' g'], ran_num+8)
    res = make_question('q7', question, ans, options)
    return res

def q8(ran_num):
    question = '8. Zinc reacts with hydrochloric acid to produce hydrogen gas and zinc (II) chloride. A reaction between 19.61 g of Zn and 18.96 g of HCl produced 0.131 g of hydrogen gas. Calculate the yield percentage of the above reaction.'
    ans = '24.9 %'
    options = randomize_options(['87.6 %', '12.5 %', '75.1 %', ans], ran_num)
    res = make_question('q8', question, ans, options)
    return res

def q9(ran_num):
    question = '9. Iron reacts with hydrochloric acid to produce hydrogen gas and ferrous chloride. 5.585 g of iron reacted with an excess amount of hydrochloric acid. Calculate the yield percentage if there is 3.130 g of iron remaining after the reaction.'
    ans = '43.96 %'
    options = randomize_options(['56.04 %', '21.57 %', '78.43 %', ans], ran_num - 3)
    res = make_question('q9', question, ans, options)
    return res

def q10(ran_num):
    question = '10. Iron reacts with hydrochloric acid to produce hydrogen gas and ferrous chloride. 5.585 g of iron reacted with an 9.130 g of hydrochloric acid. Calculate the mass of hydrogen gas formed if the yield percentage is 75%.'
    ans = '0.152 g'
    options = randomize_options(['0.304 g', '0.101 g', '0.202 g', ans], ran_num + 3)
    res = make_question('q10', question, ans, options)
    return res

def q11(ran_num):
    question = '11. Zinc reacts with hydrochloric acid to produce hydrogen gas and zinc (II) chloride. Zinc reacted with an excess amount of hydrochloric acid and produced 15.10 g of zinc (II) chloride. Calculate the mass of zinc used (reacted and non-reacted) if the yield percentage of the above reaction is 69%.'
    ans = '10.50 g'
    options = randomize_options(['5.00 g', '3.65 g', '7.24 g', ans], ran_num)
    res = make_question('q11', question, ans, options)
    return res


def learning_check_11(username):
    seed = (int(username[4:6]) * 117) + int(username[7:])
    random.seed(seed+9)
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
    return questions