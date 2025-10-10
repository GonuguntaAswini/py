#prime number : 

#method 2

num1 = 45
for i in range(2,num1):
    if num1 % i == 0:
        flag = False
        print('not a prime')
        break
if flag == True:
    print('prime')


def check_prime(num1):
    if num1 <= 1:
        return 'mot a prime'
    
    for i in range(2,num1):
        if num1 % i == 0:
            return 'not a prime'
    return 'prime'


print(check_prime(35))

#method 3

#factors of 24 => 1, 2, 3, 4, 6, 8, 12, 24
#25 => 1, 5, 25
#16 => 1, 2, 4, 8, 16
#17 => 1, 17
 
 #24 => range(2,24) => 2 to 23

def check_prime(num1):  #17 => 7 iterations
    if num1 <= 1:
        return 'mot a prime'
    
    for i in range(2,num1 // 2 + 1):
        if num1 % i == 0:
            return 'not a prime'
    return 'prime'

print(check_prime(35))

#method 4

#64 => 1 * 64 = 64
#64 => 2* 32 = 64
#64 => 4 * 16 = 64
#64 => 8 * 8 = 64
# 64 => 16 * 4 = 64
# 64 => 32 * 2 = 64
# 64 => 64 * 1 = 64

def check_prime(num1):  #17 => 3 iterations
    if num1 <= 1:
        return 'mot a prime'
    
    for i in range(2,int(num1 ** 0.5) + 1):
        if num1 % i == 0:
            return 'not a prime'
    return 'prime'

print(check_prime(35))

#assingment : 100 to 300 check the prime or non prime