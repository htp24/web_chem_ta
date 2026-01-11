import random
import math
from questions_helpers import randomize_options, make_question

abcd = ['A', 'B', 'C', 'D']

def q1(ran_num):
    res = make_question('q1', '1.', 'D', ['A', 'B', 'C', 'D'], 'lc14_q1.jpg')
    return res

def q2(ran_num):
    random.seed(ran_num)
    var1 = random.randint(11, 49) / 10.0
    var2 = random.choice(['NaCl', 'KOH', 'HCl'])
    q_options = randomize_options([f'{"{0:.2f}".format(var1)} g {var2} is completely dissolved to obtain 100.0 mL {var2} solution.', f'{"{0:.2f}".format(var1 / 10.0)} g {var2} is completely dissolved to obtain 10.0 mL {var2} solution.', f'{"{0:.2f}".format(var1 / 10.0)} g {var2} is completely dissolved to obtain 100.0 mL {var2} solution.', f'{"{0:.2f}".format(var1)} g {var2} is completely dissolved to obtain 200.0 mL {var2} solution.'], ran_num)
    question = '2. Choose the solution with the lowest concentration.<br>'
    ans = ''
    for i in range(4):
        if q_options[i] == f'{"{0:.2f}".format(var1 / 10.0)} g {var2} is completely dissolved to obtain 100.0 mL {var2} solution.':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + q_options[i] + '<br>'
    question += '<br>'
    res = make_question('q2', question, ans, abcd)
    return res

def q3(ran_num):
    random.seed(ran_num)
    vars1 = [['CuSO<sub>4</sub>', 159.6], ['NaCl', 58.44], ['FeCl<sub>3</sub>', 162.2]]
    var1 = random.choice(vars1)
    var2 = random.randint(1, 3) * 0.1
    question = f"3. Calculate the mass of {var1[0]} in 100.0 mL {var1[0]} {'{0:.4f}'.format(var2)} M aqueous solution"
    ans = '{0:.2f}'.format(var1[1] * var2 * 0.1) + ' g'
    options = randomize_options([ans, '{0:.2f}'.format(var1[1] * var2) + ' g', '{0:.2f}'.format(var1[1] * var2 * 100) + ' g', '{0:.2f}'.format(var1[1] * var2 * 100) + ' kg'], ran_num)
    res = make_question('q3', question, ans, options)
    return res

def q4(ran_num):
    question = '4. Calculate the mass of CuSO<sub>4</sub>.5H<sub>2</sub>O in 100.0 mL CuSO<sub>4</sub> 0.100 M aqueous solution'
    res = make_question('q4', question, '2.50 g', randomize_options(['2.50 g', '25.0 g', '1.60 g', '16.0 g'], ran_num+4))
    return res

def q5(ran_num):
    random.seed(ran_num+7)
    vars1 = [['CuSO<sub>4</sub>', 159.6], ['NaCl', 58.44], ['FeCl<sub>3</sub>', 162.2]]
    var1 = random.choice(vars1)
    var2 = random.randint(4, 6) * 0.01
    question = f'5. {"{0:.2f}".format(var2 * var1[1])} g of {var1[0]} was dissolved in deionized water to obtain 100.0 mL {var1[0]} solution.<br>Calculate the molar concentration of this solution.'
    ans = "{0:.2f}".format(var2 / 0.1) + ' M'
    options = randomize_options(["{0:.2f}".format(var2 / 0.05) + ' M', "{0:.2f}".format(var2 / 0.5) + ' M', "{0:.2f}".format(var2 / 0.1) + ' M', "{0:.4f}".format(var2 / 100) + ' M'], ran_num-10)
    res = make_question('q5', question, ans, options)
    return res

def q6(ran_num):
    random.seed(ran_num)
    var1 = random.randint(1, 2) * 0.1
    var2 = random.randint(2, 4) * 100.0
    question = f'6. {"{0:.2f}".format(var1 * 249.69)} g of CuSO<sub>4</sub>.5H<sub>2</sub>O was dissolved in deionized water to obtain {"{0:.2f}".format(var2)} mL CuSO<sub>4</sub> solution.<br>Calculate the molar concentration of this solution.'
    ans = "{0:.4f}".format(var1/(var2/1000.0)) + ' M'
    options = randomize_options([ans, "{0:.4f}".format(var1/var2) + ' M', "{0:.4f}".format(var1/(var2/2)) + ' M', "{0:.4f}".format(var1/(var2/2000.0)) + ' M'], ran_num-3)
    res = make_question('q6', question, ans, options)
    return res

def q7(ran_num):
    question = '7. 25.0 g of CuSO<sub>4</sub>.5H<sub>2</sub>O was dissolved in deionized water to obtain 200.0 mL CuSO<sub>4</sub> solution (solution A). Then, deionized water is added to obtain 1.0 L CuSO<sub>4</sub> solution (solution B).<br>Calculate the molar concentration of solution B.'
    options = randomize_options(['0.0100 M', '0.100 M', '1.00 M', '0.500 M'], ran_num+33)
    res = make_question('q7', question, '0.100 M', options)
    return res

def q8(ran_num):
    question = '8. 25.0 g of CuSO<sub>4</sub>.5H<sub>2</sub>O was dissolved in deionized water to obtain 200.0 mL CuSO<sub>4</sub> solution (solution A). Then, 800.0 mL of deionized water is added into the above CuSO<sub>4</sub> solution to obtain solution C.<br>Calculate the molar concentration of solution C. Assume the volume is additive'
    options = randomize_options(['0.0100 M', '0.100 M', '1.00 M', '0.500 M'], ran_num+3)
    res = make_question('q8', question, '0.100 M', options)
    return res

def q9(ran_num):
    question = '9. 25.0 g of CuSO<sub>4</sub>.5H<sub>2</sub>O was dissolved in deionized water to obtain 200.0 mL CuSO<sub>4</sub> solution (solution A). If we were to add deionized water into the above 200 mL of solution A to get a 0.2 M CuSO<sub>4</sub> solution (solution B), how many mL (or L) of solution B can we get?. Assume the volume is additive'
    options = randomize_options(['200.0 mL', '300.0 mL', '500.0 mL', '3.000 L', '5.000 L'], ran_num+3)
    res = make_question('q9', question, '500.0 mL', options)
    return res

def q10(ran_num):
    question = '10. 25.0 g of CuSO<sub>4</sub>.5H<sub>2</sub>O was dissolved in deionized water to obtain 200.0 mL CuSO<sub>4</sub> solution (solution A). If we want to get a 0.2 M CuSO<sub>4</sub> solution (solution B), how many mL (or L) of deionized water do we need to add into the above 200.0 mL solution A?. Assume the volume is additive'
    options = randomize_options(['200.0 mL', '300.0 mL', '500.0 mL', '3.000 L', '5.000 L', '4.800 L', '3.600 L'], ran_num+3)
    res = make_question('q10', question, '300.0 mL', options)
    return res

def q11(ran_num):
    question = '11. 25.0 g of CuSO<sub>4</sub>.5H<sub>2</sub>O was dissolved in deionized water to obtain 200.0 mL CuSO<sub>4</sub> solution (solution A). If we dilute 20.0 mL solution A with deionized water to obtain 100.0 mL solution B, what is the molar concentration of solution B?'
    options = randomize_options(['0.0100 M', '0.100 M', '0.500 M', '0.0200 M'], ran_num-6)
    res = make_question('q11', question, '0.100 M', options)
    return res

def q12(ran_num):
    question = '12. 25.0 g of CuSO<sub>4</sub>.5H<sub>2</sub>O was dissolved in deionized water to obtain 200.0 mL CuSO<sub>4</sub> solution (solution A). A student takes V mL of solution A and dilutes it with deionized water to obtain 100.0 mL CuSO<sub>4</sub> 0.0200 M. Calculate V.'
    options = randomize_options(['2.0 mL', '6.0 mL', '4.0 mL', '8.0 mL'], ran_num+83)
    res = make_question('q12', question, '4.0 mL', options)
    return res

def q13(ran_num):
    question = '13. A student dissolves BaCl<sub>2</sub> in deionized water to obtain 100.0 mL of BaCl<sub>2</sub> solution (solution A). Then, he adds an excess amount of Na<sub>2</sub>SO<sub>4</sub> to obtain 2.33 g white precipitate. Calculate the molar concentration of solution A'
    options = randomize_options(['0.0499 M', '0.0998 M', '0.200 M', '0.400 M'], ran_num+7)
    res = make_question('q13', question, '0.0998 M', options)
    return res

def q14(ran_num):
    question = '14. A student dissolves BaCl<sub>2</sub> in deionized water to obtain 100.0 mL of BaCl<sub>2</sub> solution (solution A). Then, he adds an excess amount of Na<sub>2</sub>SO<sub>4</sub> to obtain 2.33 g white precipitate. Calculate the molar concentration of Cl<sup>-</sup> in solution A'
    options = randomize_options(['0.0499 M', '0.0998 M', '0.200 M', '0.400 M'], ran_num)
    res = make_question('q14', question, '0.200 M', options)
    return res

def q15(ran_num):
    question = '15. A student dissolves BaCl<sub>2</sub> in deionized water to obtain 100.0 mL of BaCl<sub>2</sub> solution (solution A). Then, he adds an excess amount of Na<sub>2</sub>SO<sub>4</sub> to obtain 2.33 g white precipitate. Calculate the mass of BaCl<sub>2</sub> in solution A'
    options = randomize_options(['20.8 g', '10.4 g', '2.08 g', '1.04 g'], ran_num-8)
    res = make_question('q15', question, '2.08 g', options)
    return res

def q16(ran_num):
    question = '16. A 2.000-L sample of polluted water was analyzed for lead (II) ion, Pb<sup>2+</sup>, by adding an excess amount of sodium sulfate to it. The mass of lead (II) sulfate that precipitated was 229.8 mg. What is the mass of lead in a liter of the water? Give the answer as milligrams of lead per liter of solution.'
    options = randomize_options(['157.0 mg/L', '78.5 mg/L', '39.3 mg/L', '314.0 mg/L'], ran_num+10)
    res = make_question('q16', question, '78.5 mg/L', options)
    return res

def q17(ran_num):
    question = '17. A student dissolves NaCl in deionized water to obtain 100.0 mL of NaCl solution (solution A). Then, he adds an excess amount of Pb(NO<sub>3</sub>)<sub>2</sub> to obtain 278.1 mg precipitate. Calculate the molar concentration of NaCl in solution A'
    options = randomize_options(['0.01000 M', '0.02000 M', '0.04000 M', '0.08000 M'], ran_num)
    res = make_question('q17', question, '0.02000 M', options)
    return res

def q18(ran_num):
    question = '18. A student dissolves NaCl in deionized water to obtain 100.0 mL of NaCl solution (solution A). Then, he takes 25.0 mL solution A and adds an excess amount of Pb(NO<sub>3</sub>)<sub>2</sub> to obtain 278.1 mg precipitate. Calculate the molar concentration of NaCl in solution A'
    options = randomize_options(['0.01000 M', '0.02000 M', '0.04000 M', '0.08000 M'], ran_num)
    res = make_question('q18', question, '0.08000 M', options)
    return res

def q19(ran_num):
    question = '19. Calculate the molar concentration of ClO<sub>3</sub><sup>-</sup> ions present in a solution that results from mixing 50.0 mL of a 0.20 M Ca(ClO<sub>3</sub>)<sub>2</sub> aqueous solution with 25.0 mL of a 0.20 M NaClO<sub>4</sub> aqueous solution. Assume that the volumes are additive.'
    options = randomize_options(['0.27 M', '0.33 M', '0.13 M', '0.47 M'], ran_num+19)
    res = make_question('q19', question, '0.27 M', options)
    return res

def q20(ran_num):
    question = '20. Calculate the molar concentration of ClO<sub>3</sub><sup>-</sup> ions present in a solution that results from mixing 50.0 mL of a 0.20 M Ca(ClO<sub>3</sub>)<sub>2</sub> aqueous solution with 25.0 mL of a 0.20 M NaClO<sub>3</sub> aqueous solution. Assume that the volumes are additive.'
    options = randomize_options(['0.27 M', '0.33 M', '0.13 M', '0.47 M'], ran_num)
    res = make_question('q20', question, '0.33 M', options)
    return res

def q21(ran_num):
    question = '21. A flask contains 10.0 mL of HCl aqueous solution. This solution is titrated with 0.207 M NaOH. It takes 4.47 mL of NaOH to react completely. Calculate the molar concentration of HCl.'
    options = randomize_options(['0.463 M', '0.925 M', '0.0925 M', '0.0463 M'], ran_num+4)
    res = make_question('q21', question, '0.0925 M', options)
    return res

def q22(ran_num):
    question = '22. A flask contains 10.0 mL of H<sub>2</sub>SO<sub>4</sub> aqueous solution. This solution is titrated with 0.207 M NaOH. It takes 4.47 mL of NaOH to react completely. Calculate the molar concentration of H<sub>2</sub>SO<sub>4</sub>.'
    options = randomize_options(['0.463 M', '0.925 M', '0.0925 M', '0.0463 M'], ran_num-3)
    res = make_question('q22', question, '0.0463 M', options)
    return res

def q23(ran_num):
    question = '23. A flask contains 100.0 mL of HCl aqueous solution (solution A). A student takes 10.0 mL of solution A to titrate with 0.207 M NaOH. It takes 4.47 mL of NaOH to react completely. Calculate the molar concentration of solution A.'
    options = randomize_options(['0.463 M', '0.925 M', '0.0925 M', '0.0463 M'], ran_num+2)
    res = make_question('q23', question, '0.0925 M', options)
    return res

def q24(ran_num):
    question = '24. A flask contains 100.0 mL of HCl aqueous solution (solution A). A student takes 10.0 mL of solution A and dilutes it with deionized water to obtain 100.0 mL solution B. He takes 10.0 mL of solution B to titrate with 0.207 M NaOH. It takes 4.47 mL of NaOH to react completely. Calculate the molar concentration of solution A.'
    options = randomize_options(['0.463 M', '0.925 M', '0.0925 M', '0.0463 M'], ran_num*2)
    res = make_question('q24', question, '0.925 M', options)
    return res

def q25(ran_num):
    question = '25. Solution A contains KOH 0.10 M and NaOH 0.15 M. A student needs 25.0 mL of solution A to titrate 25.0 mL of HCl solution. Calculate the molar concentration of HCl.'
    options = randomize_options(['0.10 M', '0.15 M', '0.14 M', '0.25 M'], ran_num)
    res = make_question('q25', question, '0.25 M', options)
    return res

def q26(ran_num):
    question = '26. Solution A contains KOH 0.10 M. Solution B contains NaOH 0.15 M. A student mixes 25.0 mL of solution A with 75.0 mL of solution B to obtain 100.0 mL of solution C. He needs 25.0 mL of solution C to titrate 25.0 mL of HCl solution. Calculate the molar concentration of HCl.'
    options = randomize_options(['0.10 M', '0.15 M', '0.14 M', '0.25 M'], ran_num-9)
    res = make_question('q26', question, '0.14 M', options)
    return res

def q27(ran_num):
    question = '27. A solution of hydrogen peroxide H<sub>2</sub>O<sub>2</sub> is titrated with a solution of potassium permanganate, KMnO<sub>4</sub>. The reaction is:<br><br>5H<sub>2</sub>O<sub>2</sub> (aq) + 2KMnO<sub>4</sub> (aq) + 3H<sub>2</sub>SO<sub>4</sub> (aq) &rarr; K<sub>2</sub>SO<sub>4</sub> (aq) + 2MnSO<sub>4</sub> (aq) + 5O<sub>2</sub> (g) + 8H<sub>2</sub>O (l)<br><br>It requires 51.7 mL of 0.145 M KMnO<sub>4</sub> to titrate 40.0 g of the hydrogen peroxide solution. What is the mass percentage of H<sub>2</sub>O<sub>2</sub> in the solution.'
    options = randomize_options(['3.19 %', '1.59 %', '6.38 %', '12.8 %'], ran_num)
    res = make_question('q27', question, '1.59 %', options)
    return res



def learning_check_14(username):
    seed = (int(username[4:6]) * 117) + int(username[7:])
    random.seed(seed+7)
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
    questions.append(q21(ran_num))
    questions.append(q22(ran_num))
    questions.append(q23(ran_num))
    questions.append(q24(ran_num))
    questions.append(q25(ran_num))
    questions.append(q26(ran_num))
    questions.append(q27(ran_num))
    return questions