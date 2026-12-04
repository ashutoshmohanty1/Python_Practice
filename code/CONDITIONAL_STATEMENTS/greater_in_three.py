# Q6. Write a program to find the largest of three numbers.

n1 = int(input("Enter 1st no: "))
n2 = int(input("Enter 2nd no: "))
n3 = int(input("Enter 3rd no: "))

if n1 > n2 and n1 > n3:
    print(n1, " is greater than other two no")
elif n2 > n1 and n2 > n3:
    print(n2, " is greater than other two no")
elif n3 > n1 and n3 > n2:
    print(n3, " is greater than other two no")
elif n1 == n2 and n1 > n3:
    print(n1," and ", n2 , " both are equal and greater no")
elif n2 == n3 and n2 > n1:
    print(n2," and ", n3 , " both are equal and greater no")
else:
    print("All are equal no")