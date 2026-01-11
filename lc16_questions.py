import random
import math
from questions_helpers import randomize_options, make_question

abcd = ['A', 'B', 'C', 'D']

def q1(ran_num):
    question = '1. Consider a 50.0 L gas cylinder of nitrogen with a pressure of 9.13 atm at 21<sup>o</sup>C. Calculate the volume of nitrogen at 21<sup>o</sup>C if the pressure is changed to 2.00 atm. Assume ideal gas behavior.'
    options = randomize_options(['11.0 L', '50.0 L', '169 L', '228 L'], ran_num)
    ans = '228 L'
    res = make_question('q1', question, ans, options)
    return res

def q2(ran_num):
    question = '2. Consider a 50.0 L gas cylinder of nitrogen with a pressure of 9.13 atm at 21<sup>o</sup>C. Calculate the pressure of nitrogen if the volume is changed to 75.0 L under an isothermal process. Assume ideal gas behavior.'
    options = randomize_options(['6.09 atm', '3.09 atm', '13.7 atm', '11.7 atm'], ran_num+2)
    ans = '6.09 atm'
    res = make_question('q2', question, ans, options)
    return res

def q3(ran_num):
    question = '3. Consider a 50.0 L gas cylinder of nitrogen with a pressure of 9.13 atm at 21<sup>o</sup>C. Calculate the pressure of nitrogen if the temperature is changed to 50.0<sup>o</sup>C under an isochoric process. Assume ideal gas behavior.'
    options = randomize_options(['21.7 atm', '8.31 atm', '10.0 atm', '3.83 atm'], ran_num+3)
    ans = '10.0 atm'
    res = make_question('q3', question, ans, options)
    return res

def q4(ran_num):
    question = '4. Consider a 50.0 L gas cylinder of nitrogen with a pressure of 9.13 atm at 21<sup>o</sup>C. Calculate the temperature of nitrogen if the volume is changed to 55.0 L under an isobaric process. Assume ideal gas behavior.'
    options = randomize_options(['23.1 degree Celsius', '50.4 degree Celsius', '19.1 degree Celsius', '48.4 degree Celsius'], ran_num+4)
    ans = '50.4 degree Celsius'
    res = make_question('q4', question, ans, options)
    return res

def q5(ran_num):
    question = '5. Consider a 50.0 L gas cylinder of nitrogen with a pressure of 9.13 atm at 21<sup>o</sup>C. Calculate the temperature of nitrogen if the volume is changed to 55.0 L and the pressure is changed to 13.0 atm. Assume ideal gas behavior.'
    options = randomize_options(['187 degree Celsius', '33.0 degree Celsius', '56.0 degree Celsius', '169 degree Celsius'], ran_num+5)
    ans = '187 degree Celsius'
    res = make_question('q5', question, ans, options)
    return res

def q6(ran_num):
    question = '6. Consider a sample of an ideal gas in a closed vessel. If the volume is double and the pressure is double, the temperature is changed from T<sub>1</sub> K to T<sub>2</sub> K.<br>Choose the correct relation.'
    question_options = randomize_options(['T<sub>2</sub> = T<sub>1</sub>', 'T<sub>2</sub> = 2 T<sub>1</sub>', 'T<sub>2</sub> = 0.5 T<sub>1</sub>', 'T<sub>2</sub> = 4 T<sub>1</sub>'], ran_num+6)
    ans = ''
    for i in range(4):
        if question_options[i] == 'T<sub>2</sub> = 4 T<sub>1</sub>':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q6', question, ans, options)
    return res

def q7(ran_num):
    question = '7. Consider a sample of an ideal gas in a closed vessel. If the volume is double and the pressure is halved, the temperature is changed from T<sub>1</sub> K to T<sub>2</sub> K.<br>Choose the correct relation.'
    question_options = randomize_options(['T<sub>2</sub> = T<sub>1</sub>', 'T<sub>2</sub> = 0.25 T<sub>1</sub>', 'T<sub>2</sub> = 0.5 T<sub>1</sub>', 'T<sub>2</sub> = 4 T<sub>1</sub>'], ran_num+6)
    ans = ''
    for i in range(4):
        if question_options[i] == 'T<sub>2</sub> = T<sub>1</sub>':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q7', question, ans, options)
    return res

def q8(ran_num):
    random.seed(ran_num)
    vars1 = [['hydrogen', 2.02], ['nitrogen', 28.0134], ['carbon dioxide', 44.01], ['ammonia', 17.031]]
    var1 = random.choice(vars1)
    mol_num = random.randint(1, 99) * 0.01
    question = f'8. Calculate the mass of {"{0:.2f}".format(mol_num * 22.4)} L of {var1[0]} gas at standard pressure and temperature (STP).'
    ans = "{0:.2f}".format(mol_num * var1[1]) + ' g'
    options = randomize_options(["{0:.2f}".format(mol_num * 2.02) + ' g', "{0:.2f}".format(mol_num * 28.0134) + ' g', "{0:.2f}".format(mol_num * 44.01) + ' g', "{0:.2f}".format(mol_num * 17.031) + ' g'], ran_num + 8)
    res = make_question('q8', question, ans, options)
    return res

def q9(ran_num):
    question = '9. Calculate the volume of 1.40 g of nitrogen gas at a pressure of 9.13 atm at 21<sup>o</sup>C.'
    options = randomize_options(['264 mL', '132 mL', '66.0 mL', '33.0 mL'], ran_num + 9)
    ans = '132 mL'
    res = make_question('q9', question, ans, options)
    return res

def q10(ran_num):
    question = '10. Consider a sample of an ideal gas in a closed vessel. If the temperature is double and the volume is double, how is the change in the density of the gas?'
    options = randomize_options(['The density is the same', 'The density is double', 'The density is reduced by 50%', 'The density is reduced by 75%'], ran_num+10)
    ans = 'The density is reduced by 50%'
    res = make_question('q10', question, ans, options)
    return res

def q11(ran_num):
    question = '11. Consider a sample of an ideal gas in a closed vessel. If the pressure is double under an isothermal process, how is the change in the density of the gas?'
    options = randomize_options(['The density is the same', 'The density is double', 'The density is reduced by 50%', 'The density is reduced by 75%'], ran_num+11)
    ans = 'The density is double'
    res = make_question('q11', question, ans, options)
    return res

def q12(ran_num):
    question = '12. Consider a sample of an ideal gas in a closed vessel with a fixed volume. If the temperature is double, how is the change in the density of the gas?'
    options = randomize_options(['The density is the same', 'The density is double', 'The density is reduced by 50%', 'The density is reduced by 75%'], ran_num+12)
    ans = 'The density is the same'
    res = make_question('q12', question, ans, options)
    return res

def q13(ran_num):
    question = '13. The density of hydrogen gas at T<sub>1</sub>, p<sub>1</sub>, V<sub>1</sub> is 9.13 g/L. Calculate the density of helium at the same condition (T<sub>1</sub>, p<sub>1</sub>, V<sub>1</sub>). Assume ideal gas behavior.'
    options = randomize_options(['2.31 g/L', '4.61 g/L', '36.2 g/L', '18.1 g/L'], ran_num+13)
    ans = '18.1 g/L'
    res = make_question('q13', question, ans, options)
    return res

def q14(ran_num):
    question = '14. Calculate the density of 0.500 mol chlorine gas at 25.0<sup>o</sup>C and 1.00 atm. Assume ideal gas behavior.'
    options = randomize_options(['5.80 g/L', '2.90 g/L', '1.45 g/L', '0.725 g/L'], ran_num+14)
    ans = '2.90 g/L'
    res = make_question('q14', question, ans, options)
    return res

def q15(ran_num):
    question = '15. 0.913 g of a volatile solvent is completely vaporized to obtain 127 mL of a gas at 25.0<sup>o</sup>C and 2.00 atm. Calculate the molecular weight (molar mass) of the solvent. Assume ideal gas behavior.'
    options = randomize_options(['46 g/mol', '58 g/mol', '88 g/mol', '96 g/mol'], ran_num+15)
    ans = '88 g/mol'
    res = make_question('q15', question, ans, options)
    return res

def q16(ran_num):
    random.seed(ran_num-16)
    vars1 = [['zinc', 65.38], ['magnesium', 24.305], ['calcium', 40.078]]
    var1 = random.choice(vars1)
    mol_num = random.randint(1, 6) * 0.1
    question = f'16. {"{0:.2f}".format(var1[1] * mol_num)} g of {var1[0]} reacts with an excess amount of aqueous hydrochloric acid solution, and the reaction is complete. Calculate the volume of gas generated at standard temperature and pressure. Assume ideal gas behavior.'
    ans = "{0:.2f}".format(mol_num * 22.4) + ' L'
    options = randomize_options([ans, "{0:.2f}".format(mol_num * 22.4 * 0.8) + ' L', "{0:.2f}".format(mol_num * 1.6 * 22.4) + ' L', "{0:.2f}".format(mol_num * 2 * 22.4) + ' L'], ran_num-4)
    res = make_question('q16', question, ans, options)
    return res

def q17(ran_num):
    random.seed(ran_num-16)
    vars1 = [['magnesium', 24.305], ['calcium', 40.078], ['zinc', 65.38]]
    var1 = random.choice(vars1)
    mol_num = random.randint(5, 8) * 0.1
    var2 = random.randint(6, 8) * 0.1
    question = f'17. {"{0:.2f}".format(var1[1] * mol_num)} g of {var1[0]} is used in a process to react with an excess amount of aqueous hydrochloric acid solution. Calculate the volume of gas generated at standard temperature and pressure if the percentage yield is {"{0:.1f}".format(var2 * 100)}%. Assume ideal gas behavior.'
    ans = "{0:.2f}".format(mol_num * 22.4 * var2) + ' L'
    options = randomize_options([ans, "{0:.2f}".format(mol_num * 22.4) + ' L', "{0:.2f}".format(mol_num * var2 * 2 * 22.4) + ' L', "{0:.2f}".format(mol_num * 22.4 / var2) + ' L'], ran_num+9)
    res = make_question('q17', question, ans, options)
    return res

def q18(ran_num):
    random.seed(ran_num)
    vars1 = [['zinc', 65.38], ['magnesium', 24.305], ['calcium', 40.078]]
    var1 = random.choice(vars1)
    mol_num = random.randint(1, 6) * 0.1
    question = f'18. m g of {var1[0]} reacts with an excess amount of aqueous hydrochloric acid solution, and the reaction is complete. {"{0:.2f}".format(mol_num * 22.4)} L of gas was generated at standard temperature and pressure. Calculate m. Assume ideal gas behavior.'
    ans = "{0:.2f}".format(mol_num * var1[1]) + ' g'
    options = randomize_options([ans, "{0:.2f}".format(mol_num * var1[1] * 0.5) + ' g', "{0:.2f}".format(mol_num * 1.5 * var1[1]) + ' g', "{0:.2f}".format(mol_num * 2 * var1[1]) + ' g'], ran_num*2)
    res = make_question('q18', question, ans, options)
    return res

def q19(ran_num):
    random.seed(ran_num)
    vars1 = [['magnesium', 24.305], ['calcium', 40.078], ['zinc', 65.38]]
    var1 = random.choice(vars1)
    mol_num = random.randint(5, 8) * 0.1
    var2 = random.randint(6, 8) * 0.1
    question = f'19. m g of {var1[0]} is used in a process to react with an excess amount of aqueous hydrochloric acid solution. {"{0:.2f}".format(mol_num * 22.4)} L of gas was generated at standard temperature and pressure. Calculate m if the percentage yield is {"{0:.1f}".format(var2 * 100)}%. Assume ideal gas behavior.'
    ans = "{0:.2f}".format(mol_num * var1[1] / var2) + ' g'
    options = randomize_options([ans, "{0:.2f}".format(mol_num * var1[1]) + ' g', "{0:.2f}".format(mol_num * (var1[1] / var2) / 2) + ' g', "{0:.2f}".format(mol_num * var1[1] * var2) + ' g'], ran_num-92)
    res = make_question('q19', question, ans, options)
    return res

def q20(ran_num):
    question = '20. 6.50 g of zinc reacts with 100.0 mL of HCl 0.10 M aqueous soltuon. Calculate the volume of gas at 1.00 atm and 25.0<sup>o</sup>C if the percentage yield is 80.0%. Assume ideal gas behavior.'
    options = randomize_options(['1.22 L', '0.245 L', '0.0977 L', '2.43 L', '0.122 L'], ran_num-3)
    ans = '0.0977 L'
    res = make_question('q20', question, ans, options)
    return res


def learning_check_16(username):
    seed = (int(username[4:6]) * 117) + int(username[7:])
    random.seed(seed-7)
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