#Scope => it tells we where a particular varialbe can be acces is known as scope.if it there is a variable.
#  Scope is not onlly variables  its have a functios also
# they are 5 scope's.

# 1. Local
# 2. Enclosed
# 3. Globel scope - globel scope variable acces any where.
# 4. Bultin


# num1 = 10

# def printer ():
#     print(num1)
# printer()

# num1 = 10

# def printer ():
#     num2 = 35
#     def inner_function(): # nested 
#         print('Inner function called')
#     inner_function()
#     print(num2)
# printer()


#Enclosed scope: 

# num1 = 10

# def printer ():
#     num2 = 35
    # def inner_function(): 
#         print('Inner function called')
#         def second_function():
#             print('second_function')
#         second_function()
#     inner_function()
#     print(num2)
# printer()


# num1 = 10
# def test_function():
#     global num1
#     num1 = 20
#     globals()['num1'] = 50
#     print(num1)

# test_function()
# print(num1)

#Non local:

num1 = 10

def printer ():
    num2 = 35
    def inner_function():
        nonlocal num2
        num2 = 45 
        print(num2)
        print('Inner function called')
    inner_function()
    print(num2)
printer()

def swap():
    a, b = b, a
a = 10
b = 20

swap()
print(a, b)