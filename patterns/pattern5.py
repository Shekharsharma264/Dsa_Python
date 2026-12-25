def pattern5(n):
    for i in range(n):
        for j in range(1,n-i+1):
            print(j,end=" ")
        print()

t=int(input("enter the number of test cases:"))
for _ in range(t):
    n=int(input("enter n:"))
    pattern5(n)