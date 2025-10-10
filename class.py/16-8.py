# for i in range(1,10):
#     for j in range(1,11):
#         print(f'{i}x{j}={i*j}')
#     print()

# l=[1,2,3]
# count=0
# for i in l:  #[1,2,3]
#     count+=i  #0+1=1
#     print(count)

# l=[[1,2,3],[3,4,5],[4,7,9]]   #martics
# for i in l:
#     count=0
#     for j in i:
#         count+=j
#     print(count)


n=4
for i in range(1,n+1):   #store the 1 , 2
    for j in range(1,i+1):   # loop 1 ,  2
        print(j ,end=' ')    #print 1 , 2
    print()