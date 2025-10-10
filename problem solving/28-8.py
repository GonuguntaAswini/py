#Every number twice except one, find that odd one.
list1 = [1, 1, 2, 2, 3, 3, 5, 4, 6, 5, 6, 4]
res = 0
for i in list1:
    res = res ^ i
print(res)


#Fibnocci number:
#starting with 0, 1
#0, 1, 1, 2, 3, 5, 8, 13, 21, 34
#fib(n) = fib(n-1) + fib(n-2)

# num1, num2 = 0, 1
# n = 10

# for i in range(n):
#     temp = num1 + num2
#     print(num1)
#     num1 = num2
#     num2 = temp

# without 3rd variable

# num1, num2 = 0, 1
# n = 10

# for i in range(n):
#     print(num1)
#     num1, num2 = num2, num1 + num2


#Prefect  number => 
#6 => 1, 2, 3 => these are add to come the 6 is known as Prefect number

num1 = 12
for i in range(1, num1):
    if num1 % i == 0:
        sum = sum + i
if sum == num1:
    print(num1, 'is prefect number')