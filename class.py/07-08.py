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


while 3 > 2:
    ip_num=float(input('enter a positive number'))
    if ip_num <= 0:
        print('non positive number entered')
        break