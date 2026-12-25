def pattern3(n):
    for i in range(n):
        for j in range(i+1):
            print(j+1,end=" ")
        print()

t=int(input("enter the number of test cases:"))
for _ in range(t):
    n=int(input("enter n:"))
    pattern3(n)