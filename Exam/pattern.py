n = 5

for i in range(n):
    if i == 0 or i == n - 1:
        for j in range(1,n+1):
            print(j,end="")
    else:
        for j in range(1,n+1):
            if j == 1 or j == n:
                print(j,end="")
            else:
                print(end=" ")
    print()