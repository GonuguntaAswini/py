#Lambda function: one line annomans function

# def add (a, b):
#     return a + b
# add(2, 3)
# example_function = lambda a, b : a + b
# res = example_function(2, 3)
# print(res)

# lambda a : a ** 2
# lambda : 'hi'


#Hiher order functions : those function which takes one more functions as a function arugument.
#map, filter and reduce

#map:

def square (x):
    return x + 2
# print(list(map(lambda a : a ** 4, [1, 2, 3, 4, 5, 6])))

# def square (x):
#     return x ** 3
# print(list(map(square, [1, 4, 9, -3, 11, 33])))

#filter:
# print(list(filter(lambda x: x % 2 == 0, [1, 4, 9, -3, 11, 33])))

#Reduce:
from functools import reduce
print(reduce(lambda a, b : a + b, [1, 4, 9, -3, 11, 33]))



#list1
# k = 3
# list1 = [1, 2, 3, 4, 5, 6]
# print(list1[0 : 3])
# print(list1[3 : ])

# list1 = list1[k : ] + list1[0 : k]
# print(list1)


list1 = [1, 2, 3, 4, 5, 6]
k = 70003
k = k % len(list1)
print(list1[0 : 3])
print(list1[3 : ])

list1 = list1[k : ] + list1[0 : k]
print(list1)