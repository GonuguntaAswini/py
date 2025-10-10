# a
n = 7
mid = n // 2
for i in range(n):
    for j in range(n):
        if (j == 0 and i != 0) or (j == n - 1 and i != 0) or (i == 0 and j != 0 and j != n - 1) or (i == mid):
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()


# S
n = 7
# print("Letter S:")
for i in range(n):
    for j in range(n):
        if (i == 0) or (i == n-1) or (i == n//2) or (i < n//2 and j == 0) or (i > n//2 and j == n-1):
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()

# W
n = 7
for i in range(n):
    for j in range(2 * n-1):
        if (j == 0 or j == n-1 or i == j and i>= n // 2) or (i+j == n-1 and i >= n //2):
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()

# I
n = 7
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == n // 2:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()

# N
n = 7
for i in range(n):
    for j in range(n):
        if j == 0 or j == n - 1 or j == i:
            print("*", end="")
        else:
            print(" ", end="")
    print()

# I
n = 7
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == n // 2:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
