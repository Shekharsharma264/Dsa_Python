def pattern4(n):
    for i in range(n,0,-1):
        for j in range(i):
            print("*",end=" ")
        print()

t=int(input("enter the number of test cases:"))
for _ in range(t):
    n=int(input("enter n:"))
    pattern4(n)