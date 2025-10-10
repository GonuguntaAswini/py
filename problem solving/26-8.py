#Armstrong number:

#153 => 1 + 125 + 27 = 153
#1542 => 1 + 1296 +256 + 16 => not amstrong number


# num1 = 153
# count = 0

# while num1 > 0:
#     # digit = num1 % 10
#     count += 1
#     num1 = num1 // 10
# print(count)

# sum = 0
# while num1 > 0:
#     digit = num1 % 10
#     print(digit)
#     sum += digit ** count
#     num1 = num1 //10

# if sum == num1:
#     print('Armstrong number')
# else:
#     print('not armstrong number')



num1 = 8208
dup_num = num1
count = len(str(num1))

sum = 0
while num1 > 0:
    digit = num1 % 10
    print(digit)
    sum += digit ** count
    num1 = num1 // 10

num1 = dup_num
if sum == num1:
    print('armstrong number')
else:
    print('not armstrong number')



num1 = 10
num2 = 20

#method 1
num1, num2 = num2, num1

#method 2 => using 3rd variable
num1 = 10
num2 = 20

temp = num2
num2 = num1
num1 = temp

#method 3
num1 = 10
num2 = 20
num1 = num1 + num2 #num1 = 30
num2 = num1 - num2 #num2 =10
num1 = num1 - num2 #num1 =20

#method 4 - xor
num1 = 10
num2 = 20

num1 = num1 ^ num2 # (10 ^ 20)
num2 = num1 ^ num2 # (10 ^ 20) ^ 20 # 10 ^ 0 #10
num1 = num1 ^ num2 # (10 ^ 20) ^ 10 # 0 ^ 20 #20


