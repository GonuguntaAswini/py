while True:
    print('1. additon 2. subtraction 3. multipliction 4. division')
    choice = input('enter your choice')

    if choice == '1' or choice == 'addition':
        input_num1 = float(input('enter the number:'))
        input_num2 = float(input('enter the number:'))
        print(input_num1 + input_num2)

    elif choice == '2' or choice == 'subtraction':
        input_num1 = float(input('enter the nunber:'))
        input_num2 = float(input('enter the number:'))
        print(input_num1 - input_num2 )

    elif choice == '3' or choice == 'multipliction':
        input_num1 = float(input('enter the number:'))
        input_num2 = float(input('enter the number:'))
        print(input_num1 * input_num2)

    elif choice == '4' or choice == 'division':
        input_num1 = float(input('enter the number:'))
        input_num2 = float(input('enter the number:'))
        print(input_num1/input_num2)
    
    else:
        print('no valid option picked')
        print('--exit--')
        break




# # B(iv). 1 to 100  are divisible by 3 and 5

for i in range(1,101):
    if i % 3 == 0 and i % 5 == 0:
        print(i)



# B(vi). login sysytem

correct_possword = 'py123'
attempts = 3
while attempts:
    password = input('enter password:')
    if password == correct_possword:
        print('login successful')
        break
    elif password == correct_possword:
        print('wrong password')
    else:
        print('something went to wrong')



