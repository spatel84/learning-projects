import re
from sympy import sympify

calculator_input = input("Hello please enter your calculation ? (+ ,-,/ ,*): ")
print(calculator_input)

# if + then add
# if - then sub,
# if / then divide,
# if * then multiply
# anything else not valid
# 3+5


# Parse the string to find numerical and expression values
# def string_parser(x):
#    return re.findall('\d+',x)
#    return re.findall() 

# Store numerical in a list
numerical_character = re.findall(r'\d+',calculator_input)
print(numerical_character)

#Store expression functions in a list
calculator_function = re.findall(r'[-+*/]',calculator_input)
print(calculator_function)

#print(len(calculator_function))

running_total = ""
while len(numerical_character) !=0:
    number_item = str(numerical_character.pop(0))
    #print("Popped: ", number_item)
    #print("Remaining list: ", numerical_character)
    running_total += number_item
    #print(running_total)
    while len(calculator_function) !=0:
        calc_function_item = str(calculator_function.pop(0))
        #print("Popped: ", calc_function_item)
        #print("Remaining list: ", calculator_function)
        running_total += calc_function_item
        #print(running_total)
        if len(calculator_function) >= 1:
            break
print(running_total)
print("Calulated values is: ",float(sympify(running_total)))