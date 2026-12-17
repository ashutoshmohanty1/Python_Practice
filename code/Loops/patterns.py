# Q1. Print this pattern:
# *
# * *
# * * *
# * * * *
# * * * * *

# Code:
for i in range(1,6):
    for j in range(1, i+1):
        print("*", end=" ")
    print()


# Output:
# * 
# * * 
# * * * 
# * * * * 
# * * * * *


# ----------------------------------------------------------

# Q2. Print the inverted pattern:

# * * * * *
# * * * *
# * * *
# * *
# *

# Code:
for i in range(5,0,-1):
    for j in range(1, i+1):
        print("*", end=" ")
    print()

# Output:
# * * * * * 
# * * * * 
# * * * 
# * * 
# *


# ------------------------------------------------------

# Q3. Print this number pattern:
# 1
# 2 2
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5

# Code:
for i in range(1,6):
    for j in range(1,i+1):
        print(i,end=" ")
    print()

# Output:
# 1 
# 2 2 
# 3 3 3 
# 4 4 4 4 
# 5 5 5 5 5

# -----------------------------------------------------

# Q4. Print:
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5

# Code:
for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

# Output:
# 1 
# 1 2 
# 1 2 3 
# 1 2 3 4 
# 1 2 3 4 5 

# ---------------------------------------------------------

# Q5. Print:
# 1 2 3 4 5
# 1 2 3 4
# 1 2 3
# 1 2
# 1

# Code:
for i in range(5,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

# Output:
# 1 2 3 4 5 
# 1 2 3 4 
# 1 2 3 
# 1 2 
# 1 

# ---------------------------------------------------------

# Q6. Print:
#         *
#       * *
#     * * *
#   * * * *
# * * * * *

# Code:
for i in range(1,6):
    for space in range(5-i):
        print(" ", end=" ")
    for j in range(1,i+1):
        print("*", end=" ")
    print()

# Output:
#         * 
#       * * 
#     * * * 
#   * * * * 
# * * * * *

# -----------------------------------------------------------

# Q7. Print:
#     *
#    ***
#   *****
#  *******
# *********

# Code:
for i in range(1,6):
    for space in range(9-i):
        print("", end=" ")
    for j in range(1,2*i):
        print("*",end="")
    print()


# Output:
#     *
#    ***
#   *****
#  *******
# *********

# --------------------------------------------------------------

# Q8. Print:
# 1
# 2 3
# 4 5 6
# 7 8 9 10

# Code:
num = 1

for i in range(1, 5):
    for j in range(1, i+1):
        print(num, end=" ")
        num += 1
    print()

# Output:
# 1 
# 2 3 
# 4 5 6 
# 7 8 9 10 

# ----------------------------------------------------------------

# Q9. Print:
# 1
# 2 1
# 3 2 1
# 4 3 2 1
# 5 4 3 2 1

# Code:
for i in range(1, 6):
    for j in range(i, 0, -1):
        print(j, end=" ")
    print()
# Output:
# 1 
# 2 1 
# 3 2 1 
# 4 3 2 1 
# 5 4 3 2 1

# ---------------------------------------------------------------

# Q10. Print:
# 1 2 3 4 5
#   1 2 3 4
#     1 2 3
#       1 2
#         1

# Code:
for i in range(5, 0, -1):

    for space in range(5-i):
        print("  ", end="")

    for j in range(1, i+1):
        print(j, end=" ")

    print()

# Output:
# 1 2 3 4 5 
#   1 2 3 4 
#     1 2 3 
#       1 2 
#         1