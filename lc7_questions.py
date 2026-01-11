import random
import math
from questions_helpers import randomize_options, make_question

def q1(ran_num):
    random.seed(ran_num)
    variables1 = [['FeCl<sub>2</sub>', 'Iron (II) chloride'], ['Fe(NO<sub>3</sub>)<sub>2</sub>', 'Iron (II) nitrate'], ['FeSO<sub>4</sub>', 'Iron (II) sulfate'], ['Fe(OH)<sub>2</sub>', 'Iron (II) Hydroxide']]
    var1 = random.choice(variables1)
    question = f'1. Name the following compound: {var1[0]}'
    ans = var1[1]
    options = randomize_options([ans, ans.replace('Iron', 'Zinc'), ans.replace('Iron', 'Copper'), ans.replace('Iron', 'Ferrium')], ran_num)
    res = make_question('q1', question, ans, options)
    return res

def q2(ran_num):
    random.seed(ran_num+1)
    variables1 = [['Fe<sub>2</sub>(SO<sub>4</sub>)<sub>3</sub>', 'Iron (III) sulfate'], ['Fe<sub>2</sub>(CO<sub>3</sub>)<sub>3</sub>', 'Iron (III) carbonate']]
    var1 = random.choice(variables1)
    question = f'2. Name the following compound: {var1[0]}'
    ans = var1[1]
    options = randomize_options([ans, ans.replace('Iron', 'Ferrium'), ans.replace('Iron (III) ', 'Diiron tri'), ans.replace('Iron (III) ', 'Diferrium tri')], ran_num-1)
    res = make_question('q2', question, ans, options)
    return res

def q3(ran_num):
    random.seed(ran_num+2)
    variables1 = [['CaCl<sub>2</sub>', 'Calcium chloride'], ['CuCl<sub>2</sub>', 'Copper (II) chloride']]
    var1 = random.choice(variables1)
    question = f'3. Name the following compound: {var1[0]}'
    ans = var1[1]
    options = [ans.replace('chloride', 'dichloride'), ans, ans.replace('chloride', 'hypochlorite'), ans.replace('chloride', 'chlorite'), ans.replace('chloride ', 'chlorate'), ans.replace('chloride', 'perchlorate')]
    res = make_question('q3', question, ans, options)
    return res

def q4(ran_num):
    random.seed(ran_num*3)
    variables1 = [['NaClO', 'Sodium hypochlorite'], ['KClO', 'Potassium hypochlorite']]
    var1 = random.choice(variables1)
    question = f'4. Name the following compound: {var1[0]}'
    ans = var1[1]
    options = [ans.replace('hypochlorite', 'chloride'), ans, ans.replace('hypochlorite', 'chlorite'), ans.replace('hypochlorite', 'chlorate'), ans.replace('hypochlorite', 'perchlorate')]
    res = make_question('q4', question, ans, options)
    return res

def q5(ran_num):
    random.seed(ran_num+4)
    variables1 = [['Mg(ClO<sub>2</sub>)<sub>2</sub>', 'Magnesium chlorite'], ['Mn(ClO<sub>2</sub>)<sub>2</sub>', 'Manganese chlorite']]
    var1 = random.choice(variables1)
    question = f'5. Name the following compound: {var1[0]}'
    ans = var1[1]
    options = [ans.replace('chlorite', 'chloride'), ans.replace('chlorite', 'hypochlorite'), ans, ans.replace('chlorite', 'chlorate'), ans.replace('chlorite', 'perchlorate')]
    res = make_question('q5', question, ans, options)
    return res

def q6(ran_num):
    random.seed(ran_num+2)
    variables1 = [['Ba(ClO<sub>3</sub>)<sub>2</sub>', 'Barium chlorate'], ['Zn(ClO<sub>3</sub>)<sub>2</sub>', 'Zinc chlorate']]
    var1 = random.choice(variables1)
    question = f'6. Name the following compound: {var1[0]}'
    ans = var1[1]
    options = [ans.replace('chlorate', 'chloride'), ans.replace('chlorate', 'hypochlorite'), ans.replace('chlorate', 'chlorite'), ans, ans.replace('chlorate', 'perchlorate')]
    res = make_question('q6', question, ans, options)
    return res

def q7(ran_num):
    random.seed(ran_num*7)
    variables1 = [['Cu(ClO<sub>4</sub>)<sub>2</sub>', 'Copper perchlorate'], ['Ca(ClO<sub>4</sub>)<sub>2</sub>', 'Calcium perchlorate']]
    var1 = random.choice(variables1)
    question = f'7. Name the following compound: {var1[0]}'
    ans = var1[1]
    options = [ans.replace('perchlorate', 'chloride'), ans.replace('perchlorate', 'hypochlorite'), ans.replace('perchlorate', 'chlorite'), ans.replace('perchlorate', 'chlorate'), ans]
    res = make_question('q7', question, ans, options)
    return res

def q8(ran_num):
    res = make_question('q8', '8: Name the following compound: NH<sub>4</sub>CN', 'Ammonium cyanide', randomize_options(['Nitrogen cyanide', 'Ammonium cyanide', 'Ammonium nitride', 'Nitrogen Hydride carbide nitride'], ran_num))
    return res

def q9(ran_num):
    res = make_question('q9', '9. Name the following compound: NaHSO<sub>3</sub>', 'Sodium hydrogen sulfite or sodium bisulfite', randomize_options(['Sodium hydrogen sulfite or sodium bisulfite', 'Sodium sulfite or sodium bisulfite', 'Sodium sulfite', 'Sodium hydrogen sulfite or sodium sulfite'], ran_num+3))
    return res

def q10(ran_num):
    res = make_question('q10', '10.', 'B, C', ['A, B', 'B, C', 'A, D', 'C, D'], 'lc7_q10.jpg')
    return res

def q11(ran_num):
    res = make_question('q11', '11. Name the following compound: CO', 'Carbon monoxide', randomize_options(['Carbon dioxide', 'Carbon monooxide', 'Carbon oxide', 'Carbon monoxide'], ran_num-3))
    return res

def q12(ran_num):
    random.seed(ran_num+3)
    variables1 = [['NO<sub>2</sub>', 'Nitrogen oxide'], ['N<sub>2</sub>O<sub>3</sub>', 'Dinitrogen trioxide'], ['N<sub>2</sub>O<sub>2</sub>', 'Dinitrogen dioxide'], ['N<sub>2</sub>O<sub>4</sub>', 'Dinitrogen tetroxide']]
    var1 = random.choice(variables1)
    question = f'12. Name the following compound: {var1[0]}'
    ans = var1[1]
    options = randomize_options(['Nitrogen oxide', 'Dinitrogen trioxide', 'Dinitrogen dioxide', 'Dinitrogen tetroxide'], ran_num-4)
    res = make_question('q12', question, ans, options)
    return res

def q13(ran_num):
    random.seed(ran_num+2)
    variables1 = [['HClO<sub>2</sub>', 'Chlorous acid'], ['HClO<sub>3</sub>', 'Chloric acid'], ['HClO<sub>4</sub>', 'Perchloric acid']]
    var1 = random.choice(variables1)
    question = f'13. Name the following compound: {var1[0]}'
    ans = var1[1]
    options = randomize_options(['Hydrochloric acid', 'Chlorous acid', 'Chloric acid', 'Hypochlorous acid', 'Perchloric acid'], ran_num-1)
    res = make_question('q13', question, ans, options)
    return res

def q14(ran_num):
    res = make_question('q14', '14. Name the following compound: HI (g)', 'Hydrogen iodide', randomize_options(['Hydrogen iodide', 'Hydrogen iodite', 'Hydrogeniodic acid', 'Hydroiodic', 'Hydroiodic acid', 'Acid hydrodioic'], ran_num))
    return res

def q15(ran_num):
    res = make_question('q15', '15. Name the following compound: HI (aq)', 'Hydroiodic acid', randomize_options(['Hydrogen iodide', 'Hydrogen iodite', 'Hydrogeniodic acid', 'Hydroiodic', 'Hydroiodic acid', 'Acid hydrodioic'], ran_num))
    return res

def q16(ran_num):
    res = make_question('q16', '16. Name the following compound: CaSO<sub>4</sub>.2H<sub>2</sub>O', 'Calcium sulfate dihydrate', randomize_options(['Calcium sulfate', 'Calcium sulfate and two hydrogen oxide', 'Calcium sulfate dihydrate', 'Calcium sulfate water'], ran_num))
    return res

def q17(ran_num):
    res = make_question('q17', '17. Name the following compound: Na<sub>3</sub>N', 'Sodium nitride', randomize_options(['Sodium nitrogen', 'Sodium nitrite', 'Sodium nitride', 'Sodium nitrate'], ran_num-2))
    return res

def q18(ran_num):
    res = make_question('q18', '18. Name the following compound: NaNO<sub>2</sub>', 'Sodium nitrite', randomize_options(['Sodium nitrogen', 'Sodium nitrite', 'Sodium nitride', 'Sodium nitrate'], ran_num+6))
    return res

def q19(ran_num):
    res = make_question('q19', '19. Name the following compound: KNO<sub>3</sub>', 'Potassium nitrate', randomize_options(['Potassium nitrogen', 'Potassium nitride', 'Potassium nitride', 'Potassium nitrate'], ran_num+3))
    return res

def q20(ran_num):
    res = make_question('q20', '20.', 'A and C', ['A', 'B', 'C', 'D', 'A and C', 'B and D', 'A, B, C, D'], 'lc7_q20.jpg')
    return res

def learning_check_7(username):
    seed = (int(username[4:6]) * 117) + int(username[7:])
    random.seed(seed)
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