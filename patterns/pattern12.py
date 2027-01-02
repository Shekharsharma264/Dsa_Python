def pattern12(n):
    for i in range(1,n+1):
        for j in range(1,i + 1):
            print(j, end=" ")

        for j in range(1,2*(n-i)+1):
            print(" ", end=" ")
            
        for j in range(i+1,1,-1):
            print(j, end=" ")
        print()


t = int(input("enter number of test cases:"))
for _ in range(t):
    n = int(input("enter a number:"))
    pattern12(n)
