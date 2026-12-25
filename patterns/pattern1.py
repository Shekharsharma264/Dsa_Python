def pattern1(n):
    for i in range(n):
        for j in range(n):
            print("*", end=" ")
        print()

t=int(input("enter number of test cases:"))
for _ in range(t):
    n=int(input("enter a number:"))
    pattern1(n)