import random
import math
from questions_helpers import randomize_options, make_question

abcd = ['A', 'B', 'C', 'D']

def q1(ran_num):
    question_options = randomize_options(['KCl (aq) + Fe(NO<sub>3</sub>)<sub>2</sub> (aq) &rarr;', 'NaCl (aq) + AgNO<sub>3</sub> (aq) &rarr;', 'CaCl<sub>2</sub> (aq) + NaNO<sub>3</sub> (aq) &rarr;', 'CaCO<sub>3</sub> (s) + NaNO<sub>3</sub> (aq) &rarr;'], ran_num)
    question = '1. Which reaction can occur?<br>'
    ans = ''
    for i in range(4):
        if question_options[i] == 'NaCl (aq) + AgNO<sub>3</sub> (aq) &rarr;':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q1', question, ans, options)
    return res

def q2(ran_num):
    question_options = randomize_options(['HCl (aq) + NH<sub>3</sub> (aq) &rarr;', 'HCl (aq) + HF (aq) &rarr;', 'NaOH (aq) + KOH (aq) &rarr;', 'CaCO<sub>3</sub> (s) + Ca(OH)<sub>2</sub> (aq) &rarr;'], ran_num+2)
    question = '2. Which reaction can occur?<br>'
    ans = ''
    for i in range(4):
        if question_options[i] == 'HCl (aq) + NH<sub>3</sub> (aq) &rarr;':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q2', question, ans, options)
    return res

def q3(ran_num):
    question_options = randomize_options(['KOH (aq) + Fe(NO<sub>3</sub>)<sub>2</sub> (aq) &rarr;', 'NaCl (aq) + KNO<sub>3</sub> (aq) &rarr;', 'MgCl<sub>2</sub> (aq) + NaNO<sub>3</sub> (aq) &rarr;', 'BaCO<sub>3</sub> (s) + NaNO<sub>3</sub> (aq) &rarr;'], ran_num-2)
    question = '3. Which reaction can occur?<br>'
    ans = ''
    for i in range(4):
        if question_options[i] == 'KOH (aq) + Fe(NO<sub>3</sub>)<sub>2</sub> (aq) &rarr;':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q3', question, ans, options)
    return res

def q4(ran_num):
    question_options = randomize_options(['NaOH (aq) + NH<sub>3</sub> (aq) &rarr;', 'HCl (aq) + HCN (aq) &rarr;', 'Mg(OH)<sub>2</sub> (s) + KOH (aq) &rarr;', 'CaCO<sub>3</sub> (s) + HCl (aq) &rarr;'], ran_num)
    question = '4. Which reaction can occur?<br>'
    ans = ''
    for i in range(4):
        if question_options[i] == 'CaCO<sub>3</sub> (s) + HCl (aq) &rarr;':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q4', question, ans, options)
    return res

def q5(ran_num):
    question_options = randomize_options(['MgSO<sub>4</sub> (aq) + Fe(NO<sub>3</sub>)<sub>2</sub> (aq) &rarr;', 'NaClO (aq) + KNO<sub>3</sub> (aq) &rarr;', 'NaHSO<sub>3</sub> (aq) + NaOH (aq) &rarr;', 'BaSO<sub>4</sub> (s) + NaNO<sub>3</sub> (aq) &rarr;'], ran_num*2)
    question = '5. Which reaction can occur?<br>'
    ans = ''
    for i in range(4):
        if question_options[i] == 'NaHSO<sub>3</sub> (aq) + NaOH (aq) &rarr;':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q5', question, ans, options)
    return res

def q6(ran_num):
    question_options = randomize_options(['NaOH (aq) + KCl (aq) &rarr;', 'HCl (aq) + NaHSO<sub>3</sub> (aq) &rarr;', 'Ca(OH)<sub>2</sub> (s) + KOH (aq) &rarr;', 'CaCO<sub>3</sub> (s) + NaCl (aq) &rarr;'], ran_num*3)
    question = '6. Which reaction can occur?<br>'
    ans = ''
    for i in range(4):
        if question_options[i] == 'HCl (aq) + NaHSO<sub>3</sub> (aq) &rarr;':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q6', question, ans, options)
    return res

def q7(ran_num):
    question_options = randomize_options(['BaSO<sub>4</sub> (s) + Fe(NO<sub>3</sub>)<sub>2</sub> (aq) &rarr;', 'NaClO<sub>2</sub> (aq) + KNO<sub>3</sub> (aq) &rarr;', 'CH<sub>3</sub>COOH (aq) + NaOH (aq) &rarr;', 'K<sub>2</sub>SO<sub>4</sub> (aq) + NaNO<sub>3</sub> (aq) &rarr;'], ran_num)
    question = '7. Which reaction can occur?<br>'
    ans = ''
    for i in range(4):
        if question_options[i] == 'CH<sub>3</sub>COOH (aq) + NaOH (aq) &rarr;':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q7', question, ans, options)
    return res

def q8(ran_num):
    question_options = randomize_options(['NaOH (aq) + LiCl (aq) &rarr;', 'CH<sub>3</sub>COOH (aq) + NH<sub>3</sub> (aq) &rarr;', 'Sr(OH)<sub>2</sub> (s) + KOH (aq) &rarr;', 'K<sub>2</sub>CO<sub>3</sub> (aq) + NaCl (aq) &rarr;'], ran_num+4)
    question = '8. Which reaction can occur?<br>'
    ans = ''
    for i in range(4):
        if question_options[i] == 'CH<sub>3</sub>COOH (aq) + NH<sub>3</sub> (aq) &rarr;':
            ans = abcd[i]
        question += '<br>' + abcd[i] + '. ' + question_options[i] + '<br>'
    question += '<br>'
    options = ['A', 'B', 'C', 'D']
    res = make_question('q8', question, ans, options)
    return res

def q9(ran_num):
    question = '9. Which reactant is the acid in the following reaction:<br>HCl (aq) + H<sub>2</sub>O (l) &rarr; H<sub>3</sub>O<sup>+</sup> (aq) + Cl<sup>-</sup> (aq)<br><br>A. HCl<br><br>B. H<sub>2</sub>O<br><br>'
    options = ['A', 'B', 'A, B']
    res = make_question('q9', question, 'A', options)
    return res

def q10(ran_num):
    question = '10. Which reactant is the acid in the following reaction:<br>NH<sub>3</sub> (aq) + H<sub>2</sub>O (l) &rarr; NH<sub>4</sub><sup>+</sup> (aq) + OH<sup>-</sup> (aq)<br><br>A. NH<sub>3</sub><br><br>B. H<sub>2</sub>O<br><br>'
    options = ['A', 'B', 'A, B']
    res = make_question('q10', question, 'B', options)
    return res

def q11(ran_num):
    question = '11. Choose the reaction(s) in which water acts as an acid?<br><br>A. HCl (aq) + H<sub>2</sub>O (l) &rarr; H<sub>3</sub>O<sup>+</sup> (aq) + Cl<sup>-</sup> (aq)<br><br>B. HCN (aq) + H<sub>2</sub>O (l) &rarr; H<sub>3</sub>O<sup>+</sup> (aq) + CN<sup>-</sup> (aq)<br><br>C. HCO<sub>3</sub><sup>-</sup> (aq) + H<sub>2</sub>O (l) &rarr; H<sub>3</sub>O<sup>+</sup> (aq) + CO<sub>3</sub><sup>2-</sup> (aq)<br><br>D. CO<sub>3</sub><sup>2-</sup> (aq) + H<sub>2</sub>O (l) &rarr; HCO<sub>3</sub><sup>-</sup> (aq) + OH<sup>-</sup> (aq)'
    ans = 'D'
    options = ['A', 'B', 'C', 'D', 'A, B', 'C, D', 'A, B, C']
    res = make_question('q11', question, ans, options)
    return res

def q12(ran_num):
    question = '12. Choose the reaction(s) in which water acts as an base?<br><br>A. HCl (aq) + H<sub>2</sub>O (l) &rarr; H<sub>3</sub>O<sup>+</sup> (aq) + Cl<sup>-</sup> (aq)<br><br>B. HCN (aq) + H<sub>2</sub>O (l) &rarr; H<sub>3</sub>O<sup>+</sup> (aq) + CN<sup>-</sup> (aq)<br><br>C. HCO<sub>3</sub><sup>-</sup> (aq) + H<sub>2</sub>O (l) &rarr; H<sub>3</sub>O<sup>+</sup> (aq) + CO<sub>3</sub><sup>2-</sup> (aq)<br><br>D. CO<sub>3</sub><sup>2-</sup> (aq) + H<sub>2</sub>O (l) &rarr; HCO<sub>3</sub><sup>-</sup> (aq) + OH<sup>-</sup> (aq)<br><br>'
    ans = 'A, B, C'
    options = ['A', 'B', 'C', 'D', 'A, B', 'C, D', 'A, B, C']
    res = make_question('q12', question, ans, options)
    return res

def q13(ran_num):
    question ='13. Choose the incorrect chemical equation(s)<br><br>A. HCl (aq) + NaOH (aq) &rarr; NaCl (aq) + H<sub>2</sub>O (l)<br><br>B. HCl (aq) + Ba(OH)<sub>2</sub> (aq) &rarr; BaCl (aq) + H<sub>2</sub>O(l)<br><br>C. H<sub>2</sub>SO<sub>4</sub> + NaOH (aq) &rarr; Na<sub>2</sub>SO<sub>4</sub> + H<sub>2</sub>O (l)<br><br>D. HCN (aq) + NaOH (aq) &rarr; NaCN (aq) + H<sub>2</sub>O (l)<br><br>'
    ans = 'B'
    options = ['A', 'B', 'C', 'D', 'B, D', 'C, D']
    res = make_question('q13', question, ans, options)
    return res

def q14(ran_num):
    res = make_question('q14', '14.', 'B, C, F', ['A, F', 'B, F', 'C, F', 'D, F', 'E, F', 'C, D, F', 'B, C, F'], 'lc13_q14.jpg')
    return res

def q15(ran_num):
    res = make_question('q15', '15.', 'C, D, F', ['A, F', 'B, F', 'C, F', 'D, F', 'E, F', 'C, D, F', 'B, C, F'], 'lc13_q15.jpg')
    return res

def q16(ran_num):
    res = make_question('q16', '16.', 'D, F', ['A, F', 'B, F', 'C, F', 'D, F', 'E, F', 'C, D, F', 'B, C, F'], 'lc13_q16.jpg')
    return res

def q17(ran_num):
    question = '17. Calculate the mol number of Na<sub>3</sub>PO<sub>4</sub> obtained in the reaction between 0.3 mole of NaOH and 0.1 mole of H<sub>3</sub>PO<sub>4</sub>. Assume the yield percentage is 100%.'
    ans = '0.1 mol'
    options = ['0.05 mol', '0.1 mol', '0.2 mol', '0.3 mol', '0.4 mol']
    res = make_question('q17', question, ans, options)
    return res

def q18(ran_num):
    question = '18. Calculate the mol number of Na<sub>3</sub>PO<sub>4</sub> obtained in the reaction between 0.4 mole of NaOH and 0.1 mole of H<sub>3</sub>PO<sub>4</sub>. Assume the yield percentage is 100%.'
    ans = '0.1 mol'
    options = ['0.05 mol', '0.1 mol', '0.2 mol', '0.3 mol', '0.4 mol']
    res = make_question('q18', question, ans, options)
    return res

def q19(ran_num):
    question = '19. Calculate the mol number of Na<sub>3</sub>PO<sub>4</sub> obtained in the reaction between 0.25 mole of NaOH and 0.1 mole of H<sub>3</sub>PO<sub>4</sub>. Assume the yield percentage is 100%.'
    ans = '0.05 mol'
    options = ['0.05 mol', '0.1 mol', '0.2 mol', '0.3 mol', '0.4 mol']
    res = make_question('q19', question, ans, options)
    return res

def q20(ran_num):
    ans = 'A, B, C, E, F'
    options = ['G, H', 'A, B, E, F', 'A, C, E, F', 'A, C, D, E, F', 'A, B, C, E, F', 'A, B, C, D, E, F']
    res = make_question('q20', '20.', ans, options, 'lc13_q20.jpg')
    return res

def q21(ran_num):
    ans = 'C, E, F, G'
    options = ['E, F, G', 'C, E, F', 'A, B, E, F', 'C, E, F, G', 'A, C, E, F, G', 'A, B, C, D, E, F, G']
    res = make_question('q21', '21.', ans, options, 'lc13_q21.jpg')
    return res

def q22(ran_num):
    question = '22. Choose the oxidizing half-reaction(s)<br><br>A. Cu (s) &rarr; Cu<sup>2+</sup> (aq) + 2 e<sup>-</sup><br><br>B. Ag<sup>+</sup> (aq) + 1 e<sup>-</sup> &rarr; Ag (s)<br><br>C. N<sub>2</sub> (g) + 6 e<sup>-</sup> &rarr; 2 N<sup>3-</sup> (s)<br><br>D. 6 O<sup>2-</sup> (s) &rarr; 3O<sub>2</sub> (g) + 12 e<sup>-</sup><br><br>'
    options = ['A', 'B', 'C', 'D', 'A, B', 'A, D', 'B, C', 'B, D']
    ans = 'A, D'
    res = make_question('q22', question, ans, options)
    return res

def q23(ran_num):
    question = '23. Choose the reducing half-reaction(s)<br><br>A. Cu (s) &rarr; Cu<sup>2+</sup> (aq) + 2 e<sup>-</sup><br><br>B. Ag<sup>+</sup> (aq) + 1 e<sup>-</sup> &rarr; Ag (s)<br><br>C. N<sub>2</sub> (g) + 6 e<sup>-</sup> &rarr; 2 N<sup>3-</sup> (s)<br><br>D. 6 O<sup>2-</sup> &rarr; 3O<sub>2</sub> + 12 e<sup>-</sup><br><br>'
    options = ['A', 'B', 'C', 'D', 'A, B', 'A, D', 'B, C', 'B, D']
    ans = 'B, C'
    res = make_question('q23', question, ans, options)
    return res

def q24(ran_num):
    question = '24. Which reactant is the reducing agent in this reaction?<br>Zn (s) + Cu<sup>2+</sup> (aq) &rarr; Zn<sup>2+</sup> (aq) + Cu (s)<br><br>A. Zn<br><br>B. Cu<sup>2+</sup>'
    options = ['A', 'B', 'A, B']
    ans = 'A'
    res = make_question('q24', question, ans, options)
    return res

def q25(ran_num):
    question = '25. Which reactant is the oxidizing agent in this reaction?<br>Fe (s) + 2 H<sup>+</sup> (aq) &rarr; Fe<sup>2+</sup> (aq) + H<sub>2</sub> (g)<br><br>A. Fe<br><br>B. H<sup>+</sup>'
    options = ['A', 'B', 'A, B']
    ans = 'B'
    res = make_question('q25', question, ans, options)
    return res

def q26(ran_num):
    question = '26. Which reaction(s) can occur?<br><br>A. Li (s) + H<sub>2</sub>O (l) &rarr;<br><br>B. Pb (s) + HCl (aq) &rarr;<br><br>C. Ag (s) + CuCl<sub>2</sub> &rarr;<br><br>D. Fe (s) + CuSO<sub>4</sub> (aq) &rarr;<br><br>E. Ag (s) + HCl (aq) &rarr;<br><br>'
    ans = 'A, B, D'
    options = ['A, D', 'B, C, E', 'B, D, E', 'A, B, D', 'A, B, D, E']
    res = make_question('q26', question, ans, options)
    return res

def q27(ran_num):
    question = '27. Calculate the mass of the precipitate if 0.100 mol BaCl<sub>2</sub> reacts with an excess amount of Na<sub>2</sub>SO<sub>4</sub> aqueous solution.'
    ans = '23.3 g'
    options = randomize_options(['20.8 g', '14.2 g', '23.3 g', '5.84 g'], ran_num)
    res = make_question('q27', question, ans, options)
    return res

def q28(ran_num):
    question = '28. A student added x mol BaCl<sub>2</sub> into an excess amount of Na<sub>2</sub>SO<sub>4</sub> aqueous solution. He got 2.33 g white precipitate. Calculate x.'
    ans = '0.0100 mol'
    options = randomize_options(['0.0399 mol', '0.0100 mol', '0.0797 mol', '0.0200 mol'], ran_num*2)
    res = make_question('q28', question, ans, options)
    return res

def q29(ran_num):
    question = '29. A student mixed 0.2 mol BaCl<sub>2</sub> with 0.1 mol Na<sub>2</sub>SO<sub>4</sub> aqueous solution. Calculate the mass of the precipitate.'
    ans = '23.3 g'
    options = randomize_options(['4.66 g', '2.33 g', '46.6 g', '23.3 g'], ran_num*2)
    res = make_question('q29', question, ans, options)
    return res

def q30(ran_num):
    question = '30. How many moles of NaOH is requires to neutralize 0.1 mol H<sub>2</sub>SO<sub>4</sub>?'
    ans = '0.2 mol'
    options = randomize_options(['0.05 mol', '0.1 mol', '0.2 mol', '0.4 mol'], ran_num-4)
    res = make_question('q30', question, ans, options)
    return res

def q31(ran_num):
    question = '31. 0.65 g zinc reacted with an excess amount of hydrochloric acid. Calculate the mass of hydrogen gas generated if the yield percentage is 80%.'
    ans = '0.016 g'
    options = randomize_options(['0.016 g', '0.010 g', '0.020 g', '0.008 g', '0.025 g', '0.013 g'], ran_num)
    res = make_question('q31', question, ans, options)
    return res


def learning_check_13(username):
    seed = (int(username[4:6]) * 117) + int(username[7:])
    random.seed(seed*83)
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
    questions.append(q28(ran_num))
    questions.append(q29(ran_num))
    questions.append(q30(ran_num))
    questions.append(q31(ran_num))
    return questions