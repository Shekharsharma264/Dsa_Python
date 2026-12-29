def pattern11(n):
    for i in range(n):
        if i%2==0:
            start=1
        else:
            start=0
        for _ in range(i+1):
            print(start,end=" ")
            start=1-start
        print() 

t=int(input("enter number of test cases:"))
for _ in range(t):
    n=int(input("enter a number:"))
    pattern11(n)