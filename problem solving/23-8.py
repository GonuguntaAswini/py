#reversed the number 1476 - 6741

# num1 = 1476
# rev_num = 0
# while num1 > 0:
#     digit = num1 % 10
#     print(digit)
#     rev_num = rev_num * 10 + digit 
#     num1 = num1 // 10
# print(rev_num)

#negative number

# num1 = 1476
# flag = True
# if num1 < 0:
#     flag =False
#     num1 = num1 * -1
# rev_num = 0
# while num1 > 0:
#     digit = num1 % 10
#     print(digit)
#     rev_num = rev_num * 10 + digit 
#     num1 = num1 // 10

# if flag:
#     print(rev_num)
# else:
#     print(rev_num * -1)


#method 1

#prime number : 

num1 = 35
count = 0
for i in range(1,num1 + 1):
    if num1 % 1 == 0:
        count += 1
print('prime') if count == 2 else print('not prime')

