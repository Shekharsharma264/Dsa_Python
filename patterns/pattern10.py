def pattern10(n):
    for i in range(n):
        for _ in range(i+1):
            print("*", end=" ")
        print()
    for j in range(1,n):
        for _ in range(n-j):
            print("*",end=" ")
        print()

t=int(input("enter number of test cases:"))
for _ in range(t):
    n=int(input("enter a number:"))
    pattern10(n)