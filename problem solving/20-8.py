#2(A)
# (ii) sum of first n natural numbers

# n=25
# sum=0
# for i in range(1,n+1):
#     sum=sum+i
# print(sum)

# print((n*(n+1))/2)


# (iii)

# i=range(1,50)
# while i % 3:
#     print("even number")
# else:
#     print("odd number")

    


#(vii)

# while True:
#     num1 = int(input('enter a postive number'))
#     print(num1)
#     if num1 <= 0:
#         print('non positive number entered')
#         break



#B(V)

# while True:
#     print('1. squre 2. cube 3. exit')
#     choice = input('enter your choice')

#     if choice == '1' or choice == 'squre':
#         input_num = float(input('enter the number to squre'))
#         print(input_num**2)

#     elif choice == '2' or choice == 'cube':
#         input_num = float(input('enter the nunber to cube'))
#         print(input_num)
    
#     else:
#         print('no valid option picked')
#         print('--exit--')
#         break
    


#task addition , multipliction ,division , 

 # factorial using while loop:

n=int(input('enter a number:'))
fact=2
i=2
while i<=n:
    fact*=i
    i+=2
print('factorial of {n}is:{fact}')
