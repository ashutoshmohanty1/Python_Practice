# Q1. Print numbers from 1 to 10, but stop the loop when the number becomes 6. Use break.

# for i in range(1, 11):
#     if i == 6:
#         break
#     print(i)

#   -----------------------------------------------------------

# Q2. Print numbers from 1 to 20, but skip all multiples of 3. Use continue.

# for i in range(1, 21):
#     if i%3==0:
#         continue
#     print(i)

#   -----------------------------------------------------------

# Q3. Print only even numbers from 1 to 30 using continue.

# for i in range(1, 31):
#     if i%2!=0:
#         continue
#     print(i)

#   -----------------------------------------------------------

# Q4. Use a while loop to print numbers from 1 to 10, but stop when i becomes 8. Use break.

# i = 1
# target = 10
# stop = 8
# while i<=target:
#     if i == stop:
#         break
#     print(i)
#     i+=1

#   -----------------------------------------------------------

# Q5. Create a for loop from 1 to 5. Use pass when i == 3, and print all numbers. Observe what happens.

for i in range(1,6):
    if i == 3:
        pass
    print(i)