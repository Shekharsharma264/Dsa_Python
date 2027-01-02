def pattern14(n):
    for i in range(1,n+1):
        for j in range(1,i+1):
                print(chr(ord("@")+j),end=" ")
        print()

t=int(input("enter number of test cases:"))
for _ in range(t):
    n=int(input("enter a number:"))
    pattern14(n)