#Sort:
#key parameter of sort():

l = ['apple', 'cat', 'egg', 'ball']
l.sort()
l.sort(key = len) # it is used for a length of the input
l.sort(key=str.lower) #it is udsed for lower to upper case
print(l)

#10. copy : one list copy to another list. they are two types in copy
# 1. shalo copy , 2. deep copy
#shalo copy : If we  perfrom any operations on copied list, it will be effect the original list.
#deepcopy : if we perfrom any opertions on copied list, it wont be effect the original list.

import copy
original =[[1, 2, 3], [4, 5, 6]]
shallow = copy.copy(original)

shallow[0][0] = 99
print(original, shallow)

deepcopy = copy.deepcopy(original)
deepcopy[1][0] = 55
print(original, deepcopy)

# .........................................................

#Dictionary built in functions:

#syntax:
#     dict = {key : values}
#1. get() : To get value of particular key.

#syntax:
#    dict.get(key)   o/p:value

#    dect.get(key,'outpot')  when given key is not in dict...

d = {'apple':1, 'ball':2, 'cat':3, 'dog':4} # 
print(d.get('ball', 'not present'))

#2. keys : To get keys of a dect(list).
#syntax:
#    dict.key()    o/p: [key1, key2----]

d = {'apple':1, 'ball':2, 'cat':3, 'dog':4} # 
print(list(d.keys()))

#3. Values() : To get the values of a dect(list).
#syntax:
#    dict.values()     o/p:[values1, values2---]

d = {'apple':1, 'ball':2, 'cat':3, 'dog':4} 
print(list(d.values()))

#4. items() :  To get key value pairs (tuple).
#syntax:
#   dict.item()   o/p: (key1, value1),(key2, value2),-----

d = {'apple':1, 'ball':2, 'cat':3, 'dog':4} 
print(list(d.items()))  # o/p values are tuples.


#5. update(): To add key pair to a diect.
# syntax:
#     dict.update({key:value}) 

d = {'apple':1, 'ball':2, 'cat':3, 'dog':4} 
d.update({'elephant':5}) #o/p update the value.
print(d)

#6. pop() : To delete or remove particular key, value.
#synatx :
#   dict.pop(key) 

d = {'apple':1, 'ball':2, 'cat':3, 'dog':4} 
d.pop('cat')
print(d)

#7. clear() : to delete entire the dictionary elements.
# syntax:
#     dict.clear()  o/p:{}

d = {'apple':1, 'ball':2, 'cat':3, 'dog':4} 
d.clear()
print(d)

#8. copy : To copy a dictionary to another variabel.
#syntax:
#    dict2=dict.copy()

d = {'apple':1, 'ball':2, 'cat':3, 'dog':4} 
d2 = d.copy()
print(d2)

#9. fromkeys() : To convert list elements as key and to initalize common value to all keys in a dictionary.
#syntax:
#1.   d={}
#     d.fromkeys(list, 1)

#2.   d=dict.fromkeys(list, 1)

list_keys = ['apple', 'ball', 'cat']
d = dict.fromkeys(list_keys,3)
print(d)

#10. zip() : To convert 2 list as dictionary(key, value pair).
#syntax:
#    d=dict(zip(list_keys, list_values))

list_keys = ['apple', 'ball', 'cat']
list_values = [1, 2, 3]
d=dict(zip(list_keys, list_values))
print(d)
