def pattern6(n):
    for i in range(n):
        for j in range(i+1):
            print(i+1,end=" ")
        print()

t=int(input("enter the number of test cases:"))
for _ in range(t):
    n=int(input("enter n:"))
    pattern6(n)