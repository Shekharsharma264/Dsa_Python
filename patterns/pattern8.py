def pattern8(n):
    for i in range(n):
        for _ in range(i):
            print(" ",end=" ")
        for _ in range(2*n-(2*i+1)):
            print("*",end=" ")
        for _ in range(i):
            print(" ",end=" ")
        print()

t=int(input("enter the number of test cases:"))
for _ in range(t):
    n=int(input("enter n:"))
    pattern8(n)