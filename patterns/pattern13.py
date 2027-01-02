def pattern13(n):
    count=1
    for i in range(1,n+1):
        for _ in range(1,i+1):
                print(count,end=" ")
                count+=1
        print()

t=int(input("enter number of test cases:"))
for _ in range(t):
    n=int(input("enter a number:"))
    pattern13(n)