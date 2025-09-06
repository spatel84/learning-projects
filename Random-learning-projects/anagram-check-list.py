def is_anagram(x, y):
    x.sort()
    # print (x)
    y.sort()
    # print (y)
    if x == y:
        return True
    else:
        return False

print('Enter sting1:')
input_1 = list(input())

print('Enter sting2:')
input_2 = list(input())

anagaram_check = is_anagram(input_1, input_2)

print(anagaram_check)


