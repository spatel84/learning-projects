new_list = []

# def flatten(x):
 #   print(x)
 #   for i in x:
 #       if len(x) > 1:
 #           print(i)
 #           print(len(i)) 
   #        flatten(new_list)
  #      else:
  #          new_list.append(i)
  #          print(new_list)


def flatten(x):
    print(x)
    i = 0
    while len(x) >= 0:
       mylist = x[i]
       print(mylist)
       if not isinstance(mylist, list):
        new_list.append(mylist)
        remove = x.pop(i)
        print("removed is not a list " + str(remove)) 
       elif isinstance(mylist, list):
        if len(mylist) == 1:
            new_list.append(mylist[0])
            remove = x.pop(i)
            print("removed is a list with len 1 " + str(remove))
        elif len(mylist) == 0:
            remove = x.pop(i)
            print("removed is a list with len 0 " + str(remove))
        mylist = x
        if len(mylist) == 0:
           break
        else:
           print("flatten list ")
           flatten(mylist)
    return new_list
       
list_input = [5,[2],5]

#[[1, [2]], [3, 4]]

# outer
# [0] = [1,[2]] is the length > 1 if yes recurse
#    [0] = 1 is the length < 0 append
#    [1] = [2] is the lenth > 1 
#        [0] = 2 is the length < 0 append
# [1] = [3,4]
#     [0] = 3
#     [1] = 4


flatten_list = flatten(list_input)
print(new_list)
#print(new_list)



