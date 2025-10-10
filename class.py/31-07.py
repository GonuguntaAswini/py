# 300 units => 5 rupees per unit
# 200 to 300 => per unit cost is 3 reprees
# 100 to 300 => per unit is 2 rupees
# 0 to 100 => 0 rupees

units=int(input('enter current bill units'))
if units >= 300:
    print(units * 5)
else:
    if units >= 200:
        print(units *3)
    else:
        if units >= 100:
            print(units *2)
        else:
            print('no electicity bill')

# simple calculator

num1=float(input('enter the number'))
num2=float(input('enter 2nd operator'))
op=input('enter a oparation to preform')
if op == '+':
    print(num1+num2)
elif op =='-':
    print(num1-num2)
elif op =='*':
    print(num1*num2)
elif op =='/':
    print(num1/num2) # division by zero is not possible
else:
    print('invalid operation')


# Loops:
#   we have rwo diff loops.
#       1. for loop   2. while loop
#    same thing happing untill condion false.
#    Advantages => Saves time,saves space, flexibility.

# can we use "String,list,tuple,dict,set,range".

# ex:
for i in range(1,101): # i for itteration
    print('Aswini')

for i in 'goodmoring':
    print(i)
    print('hello')

for i in [1,3,6,19,-15]:
    print(i)

n=100
for i in range(1, n+1):
    if i% 2 ==0:  
       print(i)