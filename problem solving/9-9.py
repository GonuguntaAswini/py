# duplicate and unique numbers using for loop:

num = [1, 2, 2, 5, 4, 6, 3, 4]
d = []
u = []
for i in num:
    if num.count(i)>1:
        if i not in d:
            d.append(i)
    else: u.append(i)
print("duplicate:",*d)
print("unique:",*u)

# by using dictionary:

num = [1, 2, 2, 5, 4, 6, 3, 4]
d = []
u = []
dic = {}
for i in num:
    if i not in dic:
        dic[i] = 1
    else: dic[i] = 1
print(dic)

# reverse a list.. without using slicing

num = [1, 2, 2, 5, 4, 6, 3, 4]
print(*num[::-1]) # with slicing

num = [1, 2, 2, 5, 4, 6, 3, 4]
rev = []
for i in range (len(num)-1, -1, -1):
    rev.append(num[i])
print("reversed list:", rev)

num = [1, 2, 2, 5, 4, 6, 3, 4]
i = 0
j = len(num)-1
while i<j:
    num[i], num[j] = num[j], num[i]
    j-=1
    i+=1
print(num)

# smallest and largest elements in a list

l = [100, 1000, 999, 99, 9, 10]
max = l[0]
min = l[0]
for i in l:
    if i>max:
        max = i
    elif i<min:
        min = i
print(min, max)

