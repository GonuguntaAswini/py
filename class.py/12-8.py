# def connect_to_db(*args):
#     print('....connecting to database...')

# connect_to_db('localhost', '3306', '1234', '3456', '200')


# def connect_to_db2(**kargs):
#     print('....connecting to database...')
#     print(type(kargs))
#     print(kargs)

# connect_to_db2(db_loc='localhost', db_port='3306', db_user='1234', db_password='3456', db_pool='200')

# def connect_to_db(*a,**b):
#     print(a,b)
#     print('...connecting to database...')

# connect_to_db('localhost', '1234', '0987', '3691', '248')




#RETURN statement:

# def check_divisibility(num1):
#     if num1 % 3 == 0 and num1 % 7 == 0:
#         return True
    # else:
#         return False

# res1 = check_divisibility(24)

# if res1 == True:
#     print('coolie')
# else:
#     print('war 2')



# def simple_calc(a,b):
#     return a+b , a-b , a*b

# res = simple_calc

#Return statement once will end the function call.

# def example(num1):
#     return 3
# print('hello')
# print('hi')

# res1 = example(25)
# print(res1)


def check_knowledge (num1):
    for i in range(1, num1):
        if i % 5 == 2:
            return 1
    return 4

res1=check_knowledge(5)
print(res1)


