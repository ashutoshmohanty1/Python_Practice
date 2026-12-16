# 1. Print numbers from 1 to 5 in 5 rows using nested loops.

# code:
for i in range(1, 6):
    for j in range(1, 6):
        print(j ,end=" ")
    print()

# Output:
# 1 2 3 4 5
# 1 2 3 4 5
# 1 2 3 4 5
# 1 2 3 4 5
# 1 2 3 4 5

# ---------------------------------

# 2. Print the following output:
# 1 1
# 1 2
# 2 1
# 2 2  

# Code:
for i in range(1, 3):
    for j in range(1, 3):
        print(i, " ", j)

# Output:
# 1   1
# 1   2
# 2   1
# 2   2

# -------------------------------------

# 3. Print a 4 × 4 grid of stars:

# code:
for i in range(1, 5):
    for j in range(1, 5):
        print("*", end=" ")
    print()

# Output:
# * * * *
# * * * *
# * * * *
# * * * *

# -----------------------------------------

# 4. Print this number pattern:
# 1 2 3
# 1 2 3
# 1 2 3

# Code:
for row in range(3):
    for col in range(1, 4):
        print(col, end=" ")
    print()

# Output:
# 1 2 3
# 1 2 3
# 1 2 3

# ----------------------------------------------

# 5. Print this pattern:
# 1 1 1
# 2 2 2
# 3 3 3

# Code:
for row in range(1, 4):
    for col in range(1,4):
        print(row, end=" ")
    print()

# Output:
# 1 1 1
# 2 2 2
# 3 3 3

# -------------------------------------------

# 6. Print pairs where i ranges from 1 to 3 and j ranges from 1 to 4.

# Code:
for i in range(1,3):
    for j in range(1,4):
        print(i, j)

# Output:
# 1 1
# 1 2
# 1 3
# 2 1
# 2 2
# 2 3

# --------------------------------------------

# 7. Print multiplication tables from 1 to 5, each up to 10.

# Code:
for i in range(1,6):
    print("-"*30)
    print("Multiplication table of ", i)
    print()
    for j in range(1,11):
        output = i * j
        print(i ," x ", j ," = ", output)
    print()
print("-"*30)

#Output:
# ------------------------------
# Multiplication table of  1

# 1  x  1  =  1
# 1  x  2  =  2
# 1  x  3  =  3
# 1  x  4  =  4
# 1  x  5  =  5
# 1  x  6  =  6
# 1  x  7  =  7
# 1  x  8  =  8
# 1  x  9  =  9
# 1  x  10  =  10

# ------------------------------
# Multiplication table of  2

# 2  x  1  =  2
# 2  x  2  =  4
# 2  x  3  =  6
# 2  x  4  =  8
# 2  x  5  =  10
# 2  x  6  =  12
# 2  x  7  =  14
# 2  x  8  =  16
# 2  x  9  =  18
# 2  x  10  =  20

# ------------------------------
# Multiplication table of  3

# 3  x  1  =  3
# 3  x  2  =  6
# 3  x  3  =  9
# 3  x  4  =  12
# 3  x  5  =  15
# 3  x  6  =  18
# 3  x  7  =  21
# 3  x  8  =  24
# 3  x  9  =  27
# 3  x  10  =  30

# ------------------------------
# Multiplication table of  4

# 4  x  1  =  4
# 4  x  2  =  8
# 4  x  3  =  12
# 4  x  4  =  16
# 4  x  5  =  20
# 4  x  6  =  24
# 4  x  7  =  28
# 4  x  8  =  32
# 4  x  9  =  36
# 4  x  10  =  40

# ------------------------------
# Multiplication table of  5

# 5  x  1  =  5
# 5  x  2  =  10
# 5  x  3  =  15
# 5  x  4  =  20
# 5  x  5  =  25
# 5  x  6  =  30
# 5  x  7  =  35
# 5  x  8  =  40
# 5  x  9  =  45
# 5  x  10  =  50

# ------------------------------

# ---------------------------------------------------

# 8. Count the total number of executions when the outer loop runs 4 times and the inner loop runs 5 times. Verify your answer using a counter in Python.

# Code:
count = 0
for i in range(1, 5):
    for j in range (1,6):
        count+=1
print("Counter run:", count, "times")

# Output:
# Counter run: 20 times

# ----------------------------------------------

# 9.Print a 5 × 5 grid of numbers, where every row contains numbers from 1 to 5.

# code:
for i in range(5):
    for j in range(1, 6):
        print(j, end=" ")
    print()

# Output:
# 1 2 3 4 5 
# 1 2 3 4 5 
# 1 2 3 4 5 
# 1 2 3 4 5 
# 1 2 3 4 5

# -----------------------------------------

# 10. Print this pattern:
# 5 4 3 2 1
# 5 4 3 2 1
# 5 4 3 2 1

# code:
for i in range(3):
    j = 6
    while j>1:
        j-=1
        print(j,end=" ")
    print()

# Output:
# 5 4 3 2 1 
# 5 4 3 2 1 
# 5 4 3 2 1














