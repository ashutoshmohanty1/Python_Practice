# Q4. Take two numbers and print the greater number. Also handle the case when both are equal.

n1 = int(input("Enter first no: "))
n2 = int(input("Enter second no: "))

if n1 > n2:
    print(n1, " is greater than " , n2)
elif n1 == n2:
    print(n1 , " & " , n2, " both are equal")
else:
    print(n2, " is greater than ", n1)