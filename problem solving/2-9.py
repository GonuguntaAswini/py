#2. list.appemd() ==> to add a element in a list..

#syntax:  list_nmae.append(val)

# num = [1,2,3,4,5]
# num. append(6)


#3. list.remove(value) ==> to remove or element from a list..

#syntax : list_name.remove(val)

num = [1,2,3,4,5]
num. remove(num[1])
num. remove(3)
num. remove()  #error
num. remove(7)  #error
print(num)

#4. list.pop(index) / list.pop()

   # to remove or del a element from a list by using index...

#syntax :  

#      list_name.pop(index)
#      list.pop()

num = [1,2,3,4,5]
num.pop(num[0])  #len(num)-1
print(num)


l = [2,1,3,2,3,2]
l.remove(2)
l.remove(l[2])
l.remove(2)
print(l)


#5. list.extend(iterable_val) :  to add multiple values(iterable value) in a list...

#syntax :
#        list_name.extend(list2)

num1 = [1,2,3,4,5]
num2 = [6,7,8,9]
num1.extend([2])
print(num1)

#6. sort() : to arrange in non decreasing order....
#syntax :         
#       list_name.sort()  increasing order
#       list_name.sort(reverse = true) decreasing order


num = [1,2,3,4]
print(num.sort())
num.sort


#key parameter of sort():

l = ['apple', 'cat', 'egg', 'ball']
l.sort()
l.sort(key = len) # it is used for a length of the input
l.sort(key=str.lower) #it is udsed for lower to upper cases
print(l)


#7. insert() : to add an element in particular position.....
#syntax : 
#        list_name.insert(index,val)

num = [1,2,4,5]
num.insert(2,3)
print(num)

num1 = ['a','s','w','n','i']
num1.insert(3,'i')
print(num1)

# 8. index()
# 9. count()
# 10. copy()
# 11. min() 
# 12. max() 
# 13. sum()
# 14. clear() => list.clear