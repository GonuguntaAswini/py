#patterns : G

# n = 7
# mid = n//7
# for i in range(n):
#     for j in range(n):
#         if i == 0 or j == 0 or i == n-1 or j == n-1:
#             print('*', end='')
#         else:
#             print('*', end='')
#     print()

# M
# n = 7
# mid = n//7
# for i in range(n):
#     for j in range(n):
#         if j == 0 or (j == n-1) or (i==j and i <= mid) or (i+j<=n-1 and i<= mid):
#               print('*', end='')
#         else:
#             print('*', end='')
#     print()

# Q

# n = 7
# mid = n//7
# for i in range(n):
#     for j in range(n):
#         if j == 0 or (j == n-1) or i == 0 or i == n-1 or (i==j and i >= mid):
#             print('*', end='')
#         else:
#             print('*', end='')
#     print()
    
# for i in range(n):
#     for j in range(n):

# K
n = 7
mid = n//2
for i in range(n):
    for j in range(n):
        if j == 0 or i + j == n-1:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
n = 7
mid = n//2
for i in range(1, n):
    for j in range(n):
        if j == 0 or i == j:
            print('*', end=' ')
        else:
            print('', end=' ')
    print()
