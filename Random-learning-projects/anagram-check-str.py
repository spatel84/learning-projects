def is_anagram(x, y):
    return sorted(x) == sorted(y)

print('Enter sting1:')
input_1 = input()

print('Enter sting2:')
input_2 = input()

anagaram_check = is_anagram(input_1, input_2)

print(anagaram_check)


