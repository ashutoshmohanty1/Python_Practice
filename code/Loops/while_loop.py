# Q1. Print numbers from 1 to 10 using a while loop.

# Code:
i = 1

while i <= 10:
    print(i)
    i+=1

# Output:
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9
# 10

# --------------------------------------------------------------

# Q2. Print all odd numbers from 1 to 30.

# Code:
i = 1
target = 30

while i<= target:
    if i%2!=0:
        print(i)
    
    i+=1

# Output:
# 1
# 3
# 5
# 7
# 9
# 11
# 13
# 15
# 17
# 19
# 21
# 23
# 25
# 27
# 29

# -----------------------------------------------------------

# Q3. Print numbers from 20 to 1 in reverse order.

# Code:
i = 20
target = 1

while i >= target:
    print(i)
    i-=1

# Output:
# 20
# 19
# 18
# 17
# 16
# 15
# 14
# 13
# 12
# 11
# 10
# 9
# 8
# 7
# 6
# 5
# 4
# 3
# 2
# 1

# --------------------------------------------------------------

# Q4. Calculate the sum of numbers from 1 to 50.

# code:
i = 1
target = 50
sum = 0

while i <= target:
    sum+=i
    i+=1

print(sum)

# Output:
# 1275

# ------------------------------------------------------------

# Q5. Print the multiplication table of 7 using a while loop.

# Code:
target = 7
i = 1
output = 0
print("-"*30)
print("  multiplication table of 7")
print("-"*30)
while i <= 10:
    output=target*i
    print(target , " x ", i, " = ", output)
    i+=1

print("-"*30)

# Output:
# ------------------------------
#   multiplication table of 7
# ------------------------------
# 7  x  1  =  7
# 7  x  2  =  14
# 7  x  3  =  21
# 7  x  4  =  28
# 7  x  5  =  35
# 7  x  6  =  42
# 7  x  7  =  49
# 7  x  8  =  56
# 7  x  9  =  63
# 7  x  10  =  70
# ------------------------------









