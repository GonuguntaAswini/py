#B(vi). login page

# db_username = 'aswini'
# db_password = 'aswini123'
# remaing_chances = 3

# while remaing_chances > 0:
#   input_username = input('enter username:')
#   input_password = input('enter password:')

#   if db_username == input_username and db_password == input_password:
#     print('login succesful')
#     break
# else:
#     remaing_chances -= 1
#     print('login failed')
#     if remaing_chances == 0:
#       print('please try after 24 hrs')


#A(v).
#method 1 - using string:
# num1 = 1467
# str_num1 = str(num1) #'1467'

# print(len(str_num1))
# sum = 0

# for i in str_num1:
#     sum = sum + int(i)
# print(sum)

#method 2 - number system

# num1 = 1476

#1476 => rem = 6, flr_div = 147
#147 => rem = 7, flr_div = 14
#14 => rem = 4, flr_div = 1
#1 => rem = 1, flr_div = 0

# count = 0
# sum = 0
# while num1 > 0:
#     digit = num1 % 10
#     print(digit)
#     sum += digit
#     num1 = num1 // 10
#     count += 1
# print(count)
# print(sum)

# num1 = 1947

# count = 0
# sum = 0

# while num1 > 0:
#     digit = num1 % 10
#     print(digit)
#     sum += digit
#     num1 = num1 // 10
#     count += 1
# print(count)
# print(sum)

