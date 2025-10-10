#String built function:-

#1. strip() :- remove whitwspace (or specified character) from both ends of a string.
username = '@alluarujun '
print(username.strip() + ' hi')
 
#2. lower() :- Converts all character in a string to lowercase.
username = 'ntr'
username =username.lower()
print(username)

#3. upper() :- converts all character in a string to uppercase.
text = 'hi'
print(text.upper())

#4. find(substring) :- return the index of the first occurrence of a subsdting; return -1 if not find.
text = "hello, world!"
print(text.find("r"))
print(text.find('i'))

#5. replace(old, new) :- Replaces all occurrence of a substring with another substring.
text = 'python'
print(text.replace('python', 'coding'))

#6. spilt :- 
text = 'a$b,c'
print(text.split(','))
# print(text.split('$'))
# print(text.split('b'))

# input = input('Enter all string in csv model') 
# print(input.split(','))

# num1 = input('enter numbers in csv mode').split(',')
# print(num1)

# num1, num2, num3 = map(int, input('enter the number in csv mode').split(','))
# print(type(num1), num1)

#7. join() :- 
list1 = ['hi', 'hello']
print(','.join(list1))

#startwith() :- Return true if the string starts with the specified prefix; otherwise, true
text = 'hello'
print(text.startswith('he'))

#endswith() :- Return true if the string with the specified suffix; otherwise, false
text = 'hello'
print(text.endswith('lo'))
print(text.endswith('a'))

#count() :- Counta occurrences of a substing in a string.
text = 'gonugunta aswini'
print(text.count('n'))