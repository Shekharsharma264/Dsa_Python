def pattern9(n):
    for i in range(n):
        for _ in range(n - i - 1):
            print(" ", end=" ")
        for _ in range(2 * i + 1):
            print("*", end=" ")
        for _ in range(n - i - 1):
            print(" ", end=" ")
        print()
    for j in range(n):
        for _ in range(j):
            print(" ", end=" ")
        for _ in range(2 * n - (2 * j + 1)):
            print("*", end=" ")
        for _ in range(j):
            print(" ", end=" ")
        print()


t = int(input("enter the number of test cases:"))
for _ in range(t):
    n = int(input("enter n:"))
    pattern9(n)
