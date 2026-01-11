import random
from questions_helpers import randomize_options, make_question

def q1(ran_num):
    variables = ["sodium", "potassium"]
    var = variables[ran_num % len(variables)]
    question = '1. ' + var.capitalize() + ' chloride is dissolved in deionized water to produce the ' + var + ' chloride aqueous solution. This is:'
    res = make_question('q1', question, "Physical Change", ["Chemical Change", "Physical Change"])
    return res

def q2(ran_num):
    variables = ['methanol', 'ethanol', 'acetone']
    var = variables[ran_num % len(variables)]
    question = '2. ' + var.capitalize() + ' is dissolved in deionized water to produce the aqueous ' + var + ' solution. This is'
    res = make_question('q2', question, "Physical Change", ["Chemical Change", "Physical Change"])
    return res

def q3(ran_num):
    variables = ["calcium", "sodium", "potassium", "lithium"]
    var = variables[ran_num % len(variables)]
    question = '3. ' + var.capitalize() + ' metal is dissolved in deionized water to produce ' + var + ' hydroxide solution and hydrogen gas. This is:'
    res = make_question('q3', question, "Chemical Change", ["Chemical Change", "Physical Change"])
    return res

def q4(ran_num):
    variables = ['sodium chloride', 'sodium bromide', 'potassium chloride', 'potassium bromide']
    var = variables[ran_num % len(variables)]
    question = '4. ' + var.capitalize() + ' powder is obtained by heating the aqueous ' + var + ' solution to remove the water. This is:'
    res = make_question('q4', question, 'Physical Change', ['Chemical Change', 'Physical Change'])
    return res

def q5(ran_num):
    variables = ['copper', 'iron']
    var = variables[ran_num % len(variables)]
    question = '5. ' + var.capitalize() + ' is burned in air to produce ' + var + ' oxide. This is:'
    res = make_question('q5', question, 'Chemical Change', ['Chemical Change', 'Physical Change'])
    return res

def q6(ran_num):
    res = make_question('q6', '6. Calcium carbonate decomposes to form calcium oxide and carbon dioxide by heating. It is:', 'Chemical Change', ['Chemical Change', 'Physical Change'])
    return res

def q7(ran_num):
    res = make_question('q7', '7. Liquid water is heated to change to vapor water. It is:', 'Physical Change', ['Chemical Change', 'Physical Change'])
    return res

def q8(ran_num):
    res = make_question('q8', '8. Deionized water is obtained by separating salts from solution using a membrane. It is:', 'Physical Change', ['Chemical Change', 'Physical Change'])
    return res

def q9(ran_num):
    variables = ['fusion', 'sublimation', 'condensation', 'deposition']
    var = variables[ran_num % len(variables)]
    question = '9. Is ' + var + ' a physical change or chemical change?'
    res = make_question('q9', question, 'Physical Change', ['Chemical Change', 'Physical Change'])
    return res

def q10(ran_num):
    variables = ['zinc', 'copper', 'iron']
    var = variables[ran_num % len(variables)]
    question = '10. ' + var.capitalize() + ' reacts with oxygen to produce ' + var + ' oxide. This is called the oxidation process. Is the oxidation process a physical change or a chemical change? '
    res = make_question('q10', question, 'Chemical Change', ['Chemical Change', 'Physical Change'])
    return res

def q11(ran_num):
    res = make_question('q11', '11. "The normal melting point of water is 0 degrees Celsius". It is:', 'Physical Property', ['Chemical Property', 'Physical Property'])
    return res

def q12(ran_num):
    variables = ["sodium", "potassium", "lithium", "calcium"]
    var = variables[ran_num % len(variables)]
    question = '12. ' + var.capitalize() + ' metal can react with water. This is:'
    res = make_question('q12', question, 'Chemical Property', ['Chemical Property', 'Physical Property'])
    return res

def q13(ran_num):
    variables = ["magnesium", "carbon", "mercury"]
    var = variables[ran_num % len(variables)]
    question = '13. Is ' + var + ' an element, a compound, or a mixture?'
    res = make_question('q13', question, 'Element', ['Element', 'Compound', 'Mixture'])
    return res

def q14(ran_num):
    variables = ['carbon dioxide', 'nitrogen monoxide', 'magnesium chloride']
    var = variables[ran_num % len(variables)]
    question = '14. Is ' + var + ' an element, a compound, or a mixture?'
    res = make_question('q14', question, 'Compound', ['Element', 'Compound', 'Mixture'])
    return res

def q15(ran_num):
    res = make_question('q15', '15. Carbon dioxide and carbon monoxide are mixed in a vessel. Is this an element, a compound, or a mixture?', 'Mixture', ['Element', 'Compound', 'Mixture'])
    return res

def q16(ran_num):
    variables = ['potassium chloride', 'sodium chloride']
    var = variables[ran_num % len(variables)]
    question = '16. Is aqueous ' + var + ' solution an element, a compound, or a mixture?'
    res = make_question('q16', question, 'Mixture', ['Element', 'Compound', 'Mixture'])
    return res

def q17(ran_num):
    res = make_question('q17', '17. Silver nitrate is completely dissolved in deionized water to produce the silver nitrate aqueous solution. This solution is:', 'Homogeneous Mixture', ['Homogeneous Mixture', 'Heterogeneous Mixture'])
    return res

def q18(ran_num):
    question = '18. Sodium chloride is partly dissolved in deionized water to produce the sodium chloride aqueous solution with some remaining solid sodium chloride. This mixture is:'
    res = make_question('q18', question, 'Heterogeneous Mixture', ['Homogeneous Mixture', 'Heterogeneous Mixture'])
    return res

def q19(ran_num):
    res = make_question('q19', '19. A student mixes cooking oil with water to obtain a mixture. How many phases are in this mixture?', '2', ['1', '2', '3', '4'])
    return res

def q20(ran_num):
    res = make_question('q20', '20. A student adds sodium chloride into deionized water and the sodium chloride is partly dissolved to obtain the mixture. How many phases are in this mixture?', '2', ['1', '2', '3', '4'])
    return res

def learning_check_1(username):
    seed = (int(username[4:6]) * 100) + int(username[7:])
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