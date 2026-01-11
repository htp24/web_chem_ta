import random
import math
from questions_helpers import randomize_options, make_question

def q1(ran_num):
    res = make_question('q1', '1.', '3 atm', randomize_options(['1 atm', '2 atm', '2.5 atm', '3 atm'], ran_num), 'lc17_q1.jpg')
    return res

def q2(ran_num):
    random.seed(ran_num+2)
    vars1 = [[2.1, 1.4, 0.7], [2.1, 1.9, 1.2], [3.0, 1.4, 0.3], [2.9, 1.7, 1.0]]
    var1 = random.choice(vars1)
    question = f'2. Consider a 2.0 L gas mixture of helium, neon and hydrogen at 25<sup>o</sup>C. The partial pressure of helium, neon and hydrogen is {"{0:.1f}".format(var1[0])} atm, {"{0:.1f}".format(var1[1])} atm and {"{0:.1f}".format(var1[2])} atm, respectively. Calculate the total pressure of the mixture. Assume ideal gas behavior.'
    ans = "{0:.2f}".format(sum(var1)) + ' atm'
    options = randomize_options([ans, "{0:.2f}".format(var1[0]) + ' atm', "{0:.2f}".format(var1[1]) + ' atm',  "{0:.2f}".format(var1[2]) + ' atm'], ran_num-2)
    res = make_question('q2', question, ans, options)
    return res

def q3(ran_num):
    random.seed(ran_num+3)
    vars1 = [[2.1, 1.4, 0.7], [2.1, 1.9, 1.2], [3.0, 1.4, 0.3], [2.9, 1.7, 1.0]]
    var1 = random.choice(vars1)
    vars2 = [['helium', 0], ['neon', 1], ['hydrogen', 2]]
    var2 = random.choice(vars2)
    question = f'3. Consider a 2.0 L gas mixture of helium, neon and hydrogen at 25<sup>o</sup>C. The partial pressure of helium, neon and hydrogen is {"{0:.1f}".format(var1[0])} atm, {"{0:.1f}".format(var1[1])} atm and {"{0:.1f}".format(var1[2])} atm, respectively. Calculate the mole fraction of {var2[0]}. Assume ideal gas behavior.'
    ans = "{0:.2f}".format(var1[var2[1]]/sum(var1))
    options = randomize_options(["{0:.2f}".format(var1[1]/sum(var1)), "{0:.2f}".format(var1[0]/sum(var1)), "{0:.2f}".format(var1[2]/sum(var1)), '1.00'], ran_num-3)
    res = make_question('q3', question, ans, options)
    return res

def q4(ran_num):
    random.seed(ran_num+4)
    vars1 = [[2.1, 1.4, 0.7], [2.1, 1.9, 1.2], [3.0, 1.4, 0.3], [2.9, 1.7, 1.0]]
    var1 = random.choice(vars1)
    vars2 = [['helium', 0], ['neon', 1], ['hydrogen', 2]]
    var2 = random.choice(vars2)
    question = f'4. Consider a 2.0 L gas mixture of helium, neon and hydrogen at 25<sup>o</sup>C. The partial pressure of helium, neon and hydrogen is {"{0:.1f}".format(var1[0])} atm, {"{0:.1f}".format(var1[1])} atm and {"{0:.1f}".format(var1[2])} atm, respectively. Calculate the mole percent of {var2[0]}. Assume ideal gas behavior.'
    ans = "{0:.2f}".format(100.0 * var1[var2[1]]/sum(var1)) + '%'
    options = randomize_options(["{0:.2f}".format(100.0 * var1[1]/sum(var1)) + '%', "{0:.2f}".format(100.0 * var1[0]/sum(var1)) + '%', "{0:.2}".format(100.0 * var1[2]/sum(var1)) + '%', '100%'], ran_num-4)
    res = make_question('q4', question, ans, options)
    return res

def q5(ran_num):
    random.seed(ran_num+5)
    vars1 = [[2.1, 1.4, 0.7], [2.1, 1.9, 1.2], [3.0, 1.4, 0.3], [2.9, 1.7, 1.0]]
    var1 = random.choice(vars1)
    question = f'5. Consider a 2.0 L gas mixture of helium, neon and hydrogen at 25<sup>o</sup>C. The partial pressure of helium, neon and hydrogen is {"{0:.1f}".format(var1[0])} atm, {"{0:.1f}".format(var1[1])} atm and {"{0:.1f}".format(var1[2])} atm, respectively. Which gas has the highest mole number. Assume ideal gas behavior.'
    ans = 'Helium'
    options = randomize_options(['Neon', 'Helium', 'Hydrogen', 'All of them have the same mol fraction'], ran_num-5)
    res = make_question('q5', question, ans, options)
    return res

def q6(ran_num):
    random.seed(ran_num+6)
    vars1 = [[2.1, 1.4, 0.7], [2.1, 1.9, 1.2], [3.0, 1.4, 0.3], [2.9, 1.7, 1.0]]
    var1 = random.choice(vars1)
    var2 = random.randint(1, 10)
    question = f'6. Consider a {"{0:.1f}".format(var2)} L gas mixture of helium, neon and hydrogen at 25<sup>o</sup>C. The partial pressure of helium, neon and hydrogen is {"{0:.1f}".format(var1[0])} atm, {"{0:.1f}".format(var1[1])} atm and {"{0:.1f}".format(var1[2])} atm, respectively. Calculate the total mole number of the mixture. Assume ideal gas behavior.'
    ans = "{0:.4f}".format(sum(var1) * var2 / (0.082057 * 298.15)) + ' mol'
    options = randomize_options([ans, "{0:.4f}".format(var1[0] * var2 / (0.082057 * 298.15)) + ' mol', "{0:.4f}".format(sum(var1) * var2 / (0.082057 * 25)) + ' mol', "{0:.4f}".format(var1[0] * var2 / (0.082057 * 25.15)) + ' mol'], ran_num-6)
    res = make_question('q6', question, ans, options)
    return res

def q7(ran_num):
    random.seed(ran_num+7)
    vars1 = [[2.1, 1.4, 0.7], [2.1, 1.9, 1.2], [3.0, 1.4, 0.3], [2.9, 1.7, 1.0]]
    var1 = random.choice(vars1)
    var2 = random.randint(1, 10)
    vars3 = [['helium', 0], ['neon', 1], ['hydrogen', 2]]
    var3 = random.choice(vars3)
    question = f'7. Consider a {"{0:.1f}".format(var2)} L gas mixture of helium, neon and hydrogen at 25<sup>o</sup>C. The partial pressure of helium, neon and hydrogen is {"{0:.1f}".format(var1[0])} atm, {"{0:.1f}".format(var1[1])} atm and {"{0:.1f}".format(var1[2])} atm, respectively. Calculate the mole number of {var3[0]}. Assume ideal gas behavior.'
    ans = "{0:.4f}".format(var1[var3[1]] * var2 / (0.082057 * 298.15)) + ' mol'
    options = randomize_options(["{0:.4f}".format(sum(var1) * var2 / (0.082057 * 298.15)) + ' mol', "{0:.4f}".format(sum(var1) * var2 / (0.082057 * 25)) + ' mol', ans, "{0:.4f}".format(var1[var3[1]] * var2 / (0.082057 * 25)) + ' mol'], ran_num-7)
    res = make_question('q7', question, ans, options)
    return res

def q8(ran_num):
    random.seed(ran_num+8)
    vars1 = [[2.1, 1.4, 0.7], [2.1, 1.9, 1.2], [3.0, 1.4, 0.3], [2.9, 1.7, 1.0]]
    var1 = random.choice(vars1)
    var2 = random.randint(1, 10)
    vars3 = [['helium', 0], ['neon', 1], ['hydrogen', 2]]
    var3 = random.choice(vars3)
    question = f'7. Consider a {"{0:.1f}".format(var2)} L gas mixture of helium, neon and hydrogen at 25<sup>o</sup>C. The partial pressure of helium, neon and hydrogen is {"{0:.1f}".format(var1[0])} atm, {"{0:.1f}".format(var1[1])} atm and {"{0:.1f}".format(var1[2])} atm, respectively. Calculate the number of {var3[0]} atoms. Assume ideal gas behavior.'
    ans = "{0:.4f}".format(6.022 * var1[var3[1]] * var2 / (0.082057 * 298.15) * 10.0) + ' x 10^22 atoms'
    options = randomize_options(["{0:.4f}".format(6.022 * sum(var1) * var2 / (0.082057 * 298.15)) + ' x 10^22 atoms', "{0:.4f}".format(6.022 * var1[0] * var2 / (0.082057 * 298.15) * 10.0) + ' x 10^22 atoms', "{0:.4f}".format(6.022 * var1[1] * var2 / (0.082057 * 298.15) * 10.0) + ' x 10^22 atoms', "{0:.4f}".format(6.022 * var1[2] * var2 / (0.082057 * 298.15) * 10.0) + ' x 10^22 atoms'], ran_num-8)
    res = make_question('q8', question, ans, options)
    return res

def q9(ran_num):
    question = '9. A 1.00 L sample of an ideal gas mixture with a pressure of 1.0 atm at 25<sup>o</sup>C contains 0.28 g nitrogen gas and the rest is oxygen gas. Calculate the mol fraction of oxygen gas in the mixture.'
    options = randomize_options(['0.48', '0.52', '0.24', '0.76'], ran_num+9)
    ans = '0.76'
    res = make_question('q9', question, ans, options)
    return res

def q10(ran_num):
    question = '10. A 1.00 L sample of an ideal gas mixture with a pressure of 1.0 atm at 25<sup>o</sup>C contains 0.28 g nitrogen gas and the rest is oxygen gas. Calculate the partial pressure of oxygen gas in the mixture.'
    options = randomize_options(['0.48 atm', '0.52 atm', '0.24 atm', '0.76 atm'], ran_num+10)
    ans = '0.76 atm'
    res = make_question('q10', question, ans, options)
    return res

def q11(ran_num):
    question = '11. A 1.00 L sample of an ideal gas mixture with a pressure of 1.0 atm at 25<sup>o</sup>C contains 0.28 g nitrogen gas and the rest is oxygen gas. Calculate the mol number of oxygen gas in the mixture.'
    options = randomize_options(['1.0 x 10^-2 mol', '3.1 x 10^-2 mol', '2.0 x 10^-2 mol', '2.1 x 10^-2 mol'], ran_num+11)
    ans = '3.1 x 10^-2 mol'
    res = make_question('q11', question, ans, options)
    return res

def q12(ran_num):
    question = '12. A 1.00 L sample of an ideal gas mixture with a pressure of 1.0 atm at 25<sup>o</sup>C contains nitrogen gas and oxygen gas. The total mass of the gas mixture is 1.24 g. Calculate the partial pressure of oxygen gas in the mixture.'
    options = randomize_options(['0.64 atm', '0.36 atm', '0.58 atm', '0.42 atm'], ran_num+11)
    ans = '0.58 atm'
    res = make_question('q12', question, ans, options)
    return res

def q13(ran_num):
    question = '13. Hydrogen is produced by the reaction of zinc metal and HCl aqueous solution. The gas is collected over water. Determine the mass of hydrogen gas produced if 156 mL of gas is collected at 30<sup>o</sup>C and 769 mmHg. Assume ideal gas behavior.'
    options = randomize_options(['12.8 mg', '6.41 mg', '12.3 mg', '6.15 mg'], ran_num-13)
    ans = '12.8 mg'
    res = make_question('q13', question, ans, options)
    return res

def q14(ran_num):
    random.seed(ran_num+14)
    vars1 = (['zinc', 65.38], ['barium', 137.33])
    var1 = random.choice(vars1)
    var2 = random.randint(15, 20) * 10.0
    var3 = random.randint(25, 30)
    var4 = random.randint(767, 780)
    question = f'14. m g {var1[0]} reacts with an excess amount of hydrochloric acid aqueous solution, the reaction is complete. The gas generated is collected over water. Calculate m if {"{0:.2f}".format(var2)} mL of gas is collected at {var3}<sup>o</sup>C and {var4} mmHg. Assume ideal gas behavior.'
    ans = "{0:.4f}".format(var1[1] *  var4 * var2 / ((var3 + 273.15) * 62.36367 * 1000))
    options = randomize_options([ans, "{0:.4f}".format(var1[1] * var4 * var2 / ((var3 + 25) * 62.36367 * 1000)), "{0:.4f}".format(var1[1] * var4 * var2 / ((var3 + 273.15) * 0.082057 * 1000)), "{0:.4f}".format(var1[1] * var4 * var2 / ((var3 + 273.15) * 8.314472 * 1000))], ran_num-14)
    res = make_question('q14', question, ans, options)
    return res

def q15(ran_num):
    random.seed(ran_num+15)
    vars1 = (['zinc', 65.38], ['barium', 137.33])
    var1 = random.choice(vars1)
    var2 = random.randint(15, 20) * 10.0
    var3 = random.randint(25, 30)
    var4 = random.randint(767, 780)
    var5 = random.randint(6, 8) * 0.1
    question = f'15. m g {var1[0]} reacts with an excess amount of hydrochloric acid aqueous solution, the reaction is complete. The gas generated is collected over water. Calculate m if {"{0:.2f}".format(var2)} mL of gas is collected at {var3}<sup>o</sup>C and {var4} mmHg, and the percentage yield is {"{0:.1f}".format(var5 * 100)}%. Assume ideal gas behavior.'
    ans = "{0:.4f}".format(var1[1] * var4 * var2 / ((var3 + 273.15) * 62.36367 * var5 * 1000))
    options = randomize_options([ans, "{0:.4f}".format(var1[1] * var4 * var2 * var5 / ((var3 + 273.15) * 62.36367 * 1000)), "{0:.4f}".format(var1[1] * var4 * var2 / ((var3 + 273.15) * 0.082057 * var5 * 1000)), "{0:.4f}".format(var1[1] * var4 * var2 / ((var3 + 273.15) * 8.314472 * var5 * 1000))], ran_num-15)
    res = make_question('q15', question, ans, options)
    return res

def learning_check_17(username):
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
    questions.append(q8(ran_num))
    questions.append(q9(ran_num))
    questions.append(q10(ran_num))
    questions.append(q11(ran_num))
    questions.append(q12(ran_num))
    questions.append(q13(ran_num))
    questions.append(q14(ran_num))
    questions.append(q15(ran_num))
    return questions