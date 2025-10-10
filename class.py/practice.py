# set1={1,1,2,'str1',3,4,'str2'}
# print(set1)

# set1=set()

# frzs=([1,2,1,'str1',6,'str1'])
# print(frzs)

# dict1={
#       1:'aswini',
#       2:'haritha',
#       3:'nani',
#       4:'deppu',
#       5:'sasi',

#   }
# print(dict1)

#None

# var1=None
# print(type(var1))

#21-07-25

#range
# print(range(0,10))
# print(list(range(0,10)))

#boolean
# num1=10
# print(bool(num1))
# num2=0
# print(bool(num2))


# #membership operator:
# print(10 in[10,12,89])
# print('str' not in 'str'[::-1])
# print({10,12} in {30,16,}) #set in dict

#assingment operator: =,+=,
# n=10
# m=10
# print(id(m))

# a=19
# a+=36
# print(a)
# a*=36
# a/=36
# a%=36
# a//=36
# print(a)
# print(a)
# print(a)
# print(a)

#arthematic operators
# num1=10
# num2=0
# print(num1/num2)

#BODMAS =>

# print(2-2*4)

#relational operators or conditional operators
 #>,<,<=,>=.==.!=

# print(2>3)#False
# print(2>=3)
# print(3==2)
# print(2!=3)
# print(3<=2)
# print(5!='4')
# print('abc'<'bcdee')
# print('abc'=='bcdee')

#assignment operators : =

# num1=10
# print(num1+10)
# # print(num1)

# num1= num1 +10 #num1 +=10
# num2=30
# num2+=10
# print(num2)
# num3=50
# num3 *=20
# print(num3)
# num1 +=30
# print(num1)

# num1=30
# num1 +=20
# print(num1)

# num2=60
# num2 -=30
# print(num2)

# num3=50
# num3 *=6
# print(num3)

# num4=36
# num4 /=2
# print(num4)

# num5=12
# num5 //=3
# print(num5)

# num6=19
# num6 %=6
# print(num6)

# num7=4
# num7 **=2
# print(num7)

# num3=40
# num4=10
# num3+=num4
# print(num4)
# num1=2
# num1 <=1
# print(num1)

#numbership operators

# print(3 not in [1, 2, 3, 9, 19])
# print(3  in [1, 2, 4,19,[2,3]])  #in directory is there 3(false)
# print('i' in [1,9,3,'i'])

# dict={
#     1:'1',
#     2:'2',
#     3:'3',
# }
# print( 3 in dict )
# print(4 in dict)

#Identity operators => is , is not

# num1=30
# num2=69
# num3=30
# print(id(num1))
# print(id(num2))
# print(id(num3))

# print(num1 is  num2)
# print(num1 is num3)

# str1='good'
# str2='bad'
# print(id(str1))
# print(id(str2))

# list1=[1, 2, 3, 6, 9]
# list2=[4, 5, 7, 8]
# print(id(list1))
# print(id(list2))

#binary to decimaal
#decimal to binary

#21-07-25

# Logical operator => and, or, not

# n1=35
# print((n1>25) and (n1<50))

# print(True and True) #boolean values
# print(False and True)
# print(False and False) 


#boolean

#Any number except 0 gives to truthy value
#Any String except '' is a truthy value
#General empty datatype example are falsy value

# num1='kkkk'
# print(bool(num1))

# num2=[12]
# print(bool(num2))

# num3={1,2}
# print(bool(num3))

# num4=False
# print(bool(num4))

# num5=5.5
# print(bool(num5))

# num6=-25
# print(bool(num6))

# num7=0
# print(bool(num7))

# num8=''
# print(bool(num8))

# num9={}
# print(bool(num9))

# a=()
# print(bool(a))

# b=[55]
# print(bool(b))

# print(2 and 0) 
# print(0 and 2)
# print('' and 'temp')  #empty string is false
# print(0 and [1, 2, 3])  # 0 is false
# print(1 and True)  # 1 is true
# print(True and [])

#If first operand itself is false, then I don't have to check 2nd operand
     #output is dependent on first operand

#If first operand is true, overall output depends on 2nd operand

#or

# print(True or True)
# print(False or True)
# print(False or False)

# if first operand is true , then oI don't have to check 2nd operand
   #output is  dependent on first operand

#if 1st operand is false, overall output depends on 2nd operands
 
# print(0 or 2)
# print('' or 'temp')  
# print(5 or [1, 2, 3])  
# print(1 or True) 
# print(True or [])
# print(False or [])


#not

# print(not(True and True and False and True and True))
# print(not(False or False or True or False or False))


#Bitwise operators ==> &, |, ^, <<, >>, ~ 

# print(7 & 11)  # 7  binary is 00111
                 # 11 binary is o1o11

# print(9 | 11)  # 9 binary is 1001 
               # 11 binary is 1011

#22-07-25

# print(bin(11)) #binary number
# print(bin(22))

# print(11 | 22)
# print(11 ^ 22)
# print(3 << 2) # left shit
# print(11 >> 22) # right shift
# print(bin(55))

#~ ==> negation or one's compliment

# print(~3)
# print(~-12)
# print(~19)



#25/07/25
#conditional statement

# n=float(input('enter time:'))
# if god moring')
# elif 12<=n<=16:
#   print('good affternoon')
# elif 16<=n<=23:
#   print('good eveing')
# else:
#   print(None)

#vowels   #aeiou

# n=input('enter the string:')
# if n in 'aeiou':
#     print('it vowels')
# else:
#     print('not in aeiouu')


# ascii values: amarican standerd cod einterface  0 to 127
# 0=> None
# A to Z =>65 to 90
# a to z =>97 to 122
# 0 to 9=>48 to 57
# space =>32

# they are two mathods 
    #1.ORD 2.CHR

# print(ord('r'))
# print(chr(19))


#upper case or lower case
# n=input('enter the char:')
# if 'A' <= 'Z':  #65 to 107 <=90
#      print('upper case')
# else:
#      print(' lower case')

# n=input('enter the char:')
# if 'A' <=n<='z':
#      res=chr(ord(n)+32)
#      print(res)
# else:
#      print(' lower')


#tastks
# n=input()
# if n=='red':
#      print('stop')
# elif n=='green':
#      print('go')
# elif n=='yellow':
#      print('ready to go')
# else:
#      print('stop')


# n=input()
# if n<0:
     


#28/07/25

#looping statement

# n=9
# for s in range(1,n+1):
#     print(s)

# str='python'
# for s in str:
#     print(s)

# list=[1,2,3,4]
# for s in list:
#     print(s)

# tuple=(1,2,3,4,'str')
# for s in tuple:
#     print(s)

# dict={
#      'aswini',
#      'chini'
# }
# for s in dict:
#      print(s)

# set={10,9,3,6}
# for i in set:
#     print(i)

# n=19
# for i in range(1,11):
#     print(f"{n}x{i}={n*i}")

# list=[101,20,10,30,50,3,9]
# for s in list:
#     if s%2==0: 
#        print(s)


#29/07/25

#Naming convensions or rules

    #1. compulsory reules
        # *variables
   # _or alphabets

    #2. best practice or suggestion
        # 1. name your variables properly
        # 2. Nomenclatures => snakecase, camel case and pascal case
        # 3. constance => 

# list1 = [1,2,3,4,5]

# k=25

# database_password_changed_to = 'Something'
# DatabasePassworChanged_to = 'Something' #pascal case
# databasepasswordhanged_to = 'Something' #Camel case

# m='Something'


#Data type coversion

# num1=10
# num2=20
# print(num1+num2)

# num1=int(input('enter num1'))
# num2=int(input('enter num2'))

# print(type(num1))
# print(type(num2))

# print(int(num1)+int(num2))
# print(int(num1)-int(num2))

# print(num1+num2)
# print(num1-num2)

# flt1 = float(input('enter a number1'))
# flt2 = float(input('enter a number2'))

# num1 = 5.5
# print(num1)
# print(int(num1))
# print(num1)

# num1 = 5.5
# num2 = int(num1)
# num1 = float(num1)
# print(num1)

#task : create table in table columns and rows on the table data types



#ex:
# str1='good moring'
# print(list(str1))
# print(tuple(str1))


#30/07/25

#control satatement

# num1 =19
# if num1 % 3==0 and num1 % 3==5:
#     print('number is multiple for both')
# else:
#     print('not')



# num1 =0       #0 is a nethier positive or negative
# if num1>0:      
#     print('positive')
# else:
#     if num1 == 0:
#         print('zero')
#     else:
#       print('negative')


# num1 =-1       
# if num1>0:      
#     print('positive')
# else:
#     if num1 == 0:
#         print('zero')
#     else:
#       if num1== -1:
#           print(-1)
#       else:
#        print('negative')


# num1=15
# if num1 %15==0:
#     print('fizz buzz')
# elif num1%3==0:
#     print('buzz')
# elif num1%5==0:
#     print('fizz')
# else:
#     print('invalid')

#31/07/25

#300 units => 5 rupees per unit
#200 to 300 => per unit cost is 3 reprees
#100 to 300 => per unit is 2 rupees
#0 to 100 => 0 rupees

# units=int(input('enter current bill units'))
# if units >= 300:
#     print(units * 5)
# else:
#     if units >= 200:
#         print(unita *3)
#     else:
#         if units >= 100:
#             print(units *2)
#         else:
#             print('no electicity bill')

# simple calculator

# num1=float(input('enter the number'))
# num2=float(input('enter 2nd operator'))
# op=input('enter a oparation to preform')
# if op == '+':
#     print(num1+num2)
# elif op =='-':
#     print(num1-num2)
# elif op =='*':
#     print(num1*num2)
# elif op =='/':
#     print(num1/num2) # division by zero is not possible
# else:
#     print('invalid operation')


#Loops:
  #we have rwo diff loops.
      # 1. for loop   2. while loop
   #same thing happing untill condion false.
   #Advantages => Saves time,saves space, flexibility.

#can we use "String,list,tuple,dict,set,range".

#ex:
# for i in range(1,101): # i for itteration
#     print('Aswini')

# for i in 'goodmoring':
#     print(i)
#     print('hello')

# for i in [1,3,6,19,-15]:
#     print(i)

# n=100
# for i in range(1, n+1):
#     if i% 2 ==0:  
#        print(i)


#6/08/25

# Break:

# num1= -5
# while num1<0:
#     print(num1)
#     if num1 == -2:
#         print('loop broke because of break statement')
#         break
# print(num1*2)
# num1 +=1


# Continue:
      
# for i in range(1,22):
#     print(i)
#     if i == 5:
#         continue
#     print(i)
#     print(i)


# for i in range(1,35):
#     continue

# num1 = 5
# while num1 > 0:
#     print(num1)
#     if num1 ==3:
#         continue
#     num1 -= 1

# Pass :  it is a keyword


# for class_no in range(1,11):
#     for roll_no in range(1,31):
#         if roll_no > 5:
#             break
#         print('class',  class_no ,'roll_no',roll_no)


# for class_no in range(1,11):
#     for roll_no in range(1,31):
#         if roll_no == 5:
#             continue
#         print('class', class_no,'roll_no', roll_no )


#07/08/25

# for class_no in range(1,11):
#     for roll_no in range(1,31):
#         if class_no % 3==0 and roll_no < 15:   
#             break
#         print('class', class_no, 'roll_no',roll_no)


# for class_no in range(1,11):
#     if class_no & 1 == 0:
#         continue
#     for roll_no in range(1,31):
#         if class_no % 3==0 and roll_no < 15:   
#             continue
#         print('class', class_no, 'roll_no',roll_no)
