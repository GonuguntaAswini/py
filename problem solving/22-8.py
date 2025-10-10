#Patterns
#1. *
#   **
#   ***
#   ****
#   *****

# n=5
# for x in range(1,n+1):
#     row=''
#     for y in range (1,n+1):
#         row+='*'
#         print(row)

        # OR

# n=5
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()

#2  *****
#   ****
#   ***
#   **
#   *

#reverse pattern

# n=5
# for i in range(1,n+1):
#     for j in range(1,n-i+2):
#         print("*",end=" ")
#     print()

#single for loop

# n=5
# for i in range(1,n+1):
#     print("* " * i)

#reverse pattern

# n=5
# for i in range(n,0,-1):
#     print("* "*i)

#3 squre
#  * * * * * 
#  * * * * *
#  * * * * *
#  * * * * *
#  * * * * *

# n=5
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print("*",end=" ")
#(print()


#4 * * * * * 
#  *       *
#  *       *
#  *       *
#  * * * * *

n=5
for i in range(1,n+1):
    if i == 1 or i==n:
      print("* " *n)
    else:
       print("* "+"  "*(n-2)+"*")
print()