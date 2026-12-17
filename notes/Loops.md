# Lesson 6 – Loop in Python

## 1. What are loops in python?
* A loop is used to execute a block of code repeatedly until a particular condition is met or a sequence is complete.

### Without loops:
```python
print("Hello")
print("Hello")
print("Hello")
print("Hello")
print("Hello")
```
Here, we write the same statement five times.

### With loops:
```python
for i in range(5):
    print("Hello")
```
Output:
```text
Hello
Hello
Hello
Hello
Hello
```
Both produce the same output, but loops make our code shorter, cleaner, and easier to maintain.

------------------

### Why do we use loops ?
1. To avoid writing repetitive code.
2. To process multiple values.
3. To perform repetitive calculations.
4. To work with lists, strings, and other collections.
5. To build real-world applications.
-----------------

## 2. Types of loops in Python
Python mainly provide two types of loops:

# Lesson 6 – Part 1: For Loop in Python

### 1. For loop
Used when we want to iterate over a sequence or repeat something a known number of times.
```python
for i in range(5):
    print(i)
```

### 2. while loop
Used when we want to repeat something as long as a condition is True.
```python
i = 1

while i <= 5:
    print(i)
    i += 1
```
-----------------

## 3. for loop
The for loop executes a block of code for every item in a sequence.

Syntax
```python
for variable in sequence:
    # code to execute
```
### Let's understand with an example:
```python
for i in range(5):
    print(i)
```
Output:
```text
0
1
2
3
4
```

### Example 2: Print numbers from 1 to 10
```python
for i in range(1, 11):
    print(i)
```
Output:
```text
1
2
3
4
5
6
7
8
9
10
```
### Example 3: Print a name 5 times
```python
for i in range(5):
    print("Python")
```

### Example 4: Sum of numbers from 1 to 10
```python
total = 0

for i in range(1, 11):
    total += i

print("Total:", total)
```
Output:
```text
Total: 55
```

---------------------------
## 4. Important: range() function
- The `range()` function generates a sequence of numbers.
- It is commonly used with `for` loops.
- There are three ways to use `range()`.

### 1. range(stop)
```python
for i in range(5):
    print(i)
```
output: `0 1 2 3 4`

### 2. range(start, stop)
```python
for i in range(1, 6):
    print(i)
```
Output: `1 2 3 4 5`

### 3. range(start, stop, step)
```python
for i in range(1, 11, 2):
    print(i)
```
Output:
```text
1
3
5
7
9
```

> Here:
>> start = starting number.
>> stop = ending boundary (not included).
>> step = difference between numbers.

You can also count backwards:
```python
for i in range(10, 0, -1):
    print(i)
```
Output: `10, 9, 8, 7, 6, 5, 4, 3, 2, 1`

## 5. Important rules to remember
- Python indexing starts from 0.
- The `stop` value in `range()` is excluded.
- The step can be positive or negative.
- A `for` loop automatically moves to the next item.
- Indentation is mandatory in Python loops.

---------------------------------------------

# Lesson 6 – Part 2: while Loop in Python
## 1. What is a While loop ?
- A while loop is used to execute a block of code repeatedly as long as a given condition is True.

In simple words:
- While the condition is True, keep executing the code.

### Example: Print numbers from 1 to 5
```python
i = 1

while i <= 5:
    print(i)
    i += 1
```
Output:
```text
1
2
3
4
5
```
-------------------
## 2. Syntax of while loop
```python
while condition:
    # code to execute
    # update condition
```
- There are three important things:
1. Initialize a variable.
2. Check the condition.
3. Update the variable inside the loop.
- If you forget to update the variable, you may create an infinite loop.

-------------
## 3. More examples
### Example 1: Print numbers from 1 to 10
```python
i = 1

while i <= 10:
    print(i)
    i += 1
```

### Example 2: Print even numbers from 1 to 20
```python
i = 2

while i <= 20:
    print(i)
    i += 2
```
Output:
```text
2
4
6
8
10
12
14
16
18
20
```

### Example 3: Print numbers in reverse order
```python
i = 10

while i >= 1:
    print(i)
    i -= 1
```
Output:
```text
10
9
8
7
6
5
4
3
2
1
```

### Example 4: Sum of numbers from 1 to 10
```python
i = 1
total = 0

while i <= 10:
    total += i
    i += 1

print("Total:", total)
```
Output:
```text
Total: 55
```

----------------------
## 4. What is an infinite loop?
- An infinite loop is a loop that never stops because its condition always remains True.

Example:
```python
i = 1

while i <= 5:
    print(i)
```
Here, we forgot:
`i += 1`

- Therefore, `i` always remains 1, and the condition is always True.
- `Warning:` This program will keep printing 1 until you interrupt it.
- To stop a running Python program in your terminal, press `Ctrl + C`.

--------------------------------------------------------------

# Lesson 6 – Part 3: break, continue, and pass in Python
- Python statements that control how loops execute.

1. break
2. continue
3. pass

## 1. break statement
- The `break` statement is used to immediately stop a loop, even if the loop condition is still `True`.

### Example 1: Using break with a for loop
```python
for i in range(1, 11):
    if i == 5:
        break

    print(i)
```
Output:
```text
1
2
3
4
```
How does it work?
| Iteration | i | Condition i == 5 | Action |
| --------- | - | ---------------- | ------ |
| 1 | 1 | False | Print 1 |
| 2 | 2 | False | Print 2 |
| 3 | 3 | False | Print 3 |
| 4 | 4 | False | Print 4 |
| 5 | 5 | True | Stop loop |

* When i becomes 5, Python executes `break` and immidiately terminates the loop
---------------------------

### Example 2: Using break with a while loop
```python
i = 1

while i <= 10:
    if i == 6:
        break

    print(i)
    i += 1
```
Output:
```text
1
2
3
4
5
```
--------------------------
### Real-world example: Finding a number
- Imagine you have a list of numbers and want to stop searching once you find the target.

```python
numbers = [10, 20, 30, 40, 50]

target = 30

for num in numbers:
    if num == target:
        print("Number found!")
        break
```
Output:
```text
Number found!
```
* **Remember:** `break` terminates the nearest enclosing loop, not just the current iteration.
--------------------------------------------

## 2. continue statement
- The continue statement is used to skip the current iteration and move to the next iteration of the loop.
- Unlike `break`, it does not terminate the entire loop.

### Example 1: Skip number 5
```python
for i in range(1, 11):
    if i == 5:
        continue

    print(i)
```
Output:
```text
1
2
3
4
6
7
8
9
10
```
__What happened?__
- Python starts from 1.
- When i becomes 5, continue executes.
- Python skips print(i) for that iteration.
- The loop continues with 6.
------------------------------------
### Example 2: Print only odd numbers using continue
```python
for i in range(1, 11):
    if i % 2 == 0:
        continue

    print(i)
```
Output:
```text
1
3
5
7
9
```
__Explanation:__
- i % 2 == 0 checks whether the number is even.
- If even, continue skips that iteration.
- Odd numbers are printed.
----------------------------------

### Example 3: Using continue with while loop
```python
i = 0

while i < 10:
    i += 1

    if i == 5:
        continue

    print(i)
```
Output:
```text
1
2
3
4
6
7
8
9
10
```
Notice that we increment i before continue. This is important in a while loop. Otherwise, you might accidentally create an infinite loop.

----------------------------------------------

## 3. pass statement
* The `pass` statement does absolutely nothing.
* It is used as a placeholder when Python requires a statement, but you don't want to write the actual code yet.

### Example 1: Using pass in a for loop
```python
for i in range(1, 6):
    if i == 3:
        pass

    print(i)
```
Output:
```text
1
2
3
4
5
```
__Why does it print 3?__

Because `pass` does not skip or stop anything. Python simply moves to the next statement.
-------------------------------

### Example 2: Empty while loop
```python
i = 1

while i <= 5:
    pass
```
[!Warning]
This creates an infinite loop because `i` never changes.
-------------------------------

### Example 3: Placeholder for future code
```python
age = 20

if age >= 18:
    pass
else:
    print("Not eligible")
```
Here, `pass` means we haven't implemented the logic for eligible users yet.
------------------------------------

## 4. Difference between break, continue, and pass
This is very important for interviews and practical programming.

| Statement | What it does |
| :-------- | -----------: |
| break | Terminates the entire nearest loop |
| continue | Skips the current iteration |
| pass | Does nothing; acts as a placeholder |

-------------------------------------------------

# Lesson 6 – Part 4: Nested Loops in Python

## 1. What are nested loops?
A nested loop means __a loop inside another loop__.

In simple words:
* Outer loop Controls the main repetitions.
* Inner loop: Executes completely for every iteration of the outer loop.

### Example 1: Basic nested for loop
```python
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)
```
Output:
```text
1 1
1 2
1 3
2 1
2 2
2 3
3 1
3 2
3 3
```
**How does it works ?**
Lets understand step by step.

**First iteration:**
- Outer loop: i = 1
- Inner loop: j = 1, then j = 2, then j = 3.
- Inner loop finishes.
**Second iteration:**
- Outer loop: i = 2
- Inner loop starts again from j = 1.
- Then j = 2 and j = 3.
**Third iteration:**
- Outer loop: i = 3
- Inner loop runs again from j = 1 to j = 3.
**Execution flow**

Outer loop: i = 1

Inner loop: j = 1 → 2 → 3

Outer loop: i = 2

Inner loop: j = 1 → 2 → 3

Outer loop: i = 3

Inner loop: j = 1 → 2 → 3

The inner loop executes 3 times for each outer iteration.

__Important formula:__
If the outer loop runs 3 times and the inner loop runs 3 times:

Total executions = 3 × 3 = 9.
-------------------------------------------------

## 2. Nested loops with different ranges
Example:
```python
for i in range(1, 4):
    for j in range(1, 5):
        print(i, j)
```
Here:
- Outer loop run 3 times.
- Inner loop runs 4 times.
Total executions = 3 x 4 = 12.
------------------------------------------

## 3. Printing a multiplication table using nested loops
Let's print multiplication tables from 2 to 5.
```python
for i in range(2, 6):
    print("Multiplication table of", i)

    for j in range(1, 11):
        print(i, "x", j, "=", i * j)

    print("-" * 20)
```
Output starts like this:
```text
Multiplication table of 2
2 x 1 = 2
2 x 2 = 4
2 x 3 = 6
...
2 x 10 = 20
--------------------
Multiplication table of 3
3 x 1 = 3
3 x 2 = 6
...

```
**Explanation:**
- Outer loop selects the multiplication table.
- Inner loop calculates each multiplication.
- When the inner loop finishes, the next table begins.
This is a practical example of nested loops.
--------------------------------------

## 4. Nested while loops
We can also put one `while` loop inside another `while` loop.

Example:
```python
i = 1

while i <= 3:
    j = 1

    while j <= 3:
        print(i, j)
        j += 1

    i += 1
```
Output:
```text
1 1
1 2
1 3
2 1
2 2
2 3
3 1
3 2
3 3
```
**Important:** Notice that `j = 1` is inside the outer loop.

__Why?__

Because every time the outer loop starts a new iteration, we need to reset the inner loop counter.

If you don't reset it, the inner loop might not execute again.
--------------------------------

## 5. Using break in nested loops
Remember, `break` only stops the nearest enclosing loop.

Example:
```python
for i in range(1, 4):
    for j in range(1, 4):

        if j == 3:
            break

        print(i, j)
```
Output:
```text
1 1
1 2
2 1
2 2
3 1
3 2
```
Here, the inner loop stops whenever `j == 3`, but the outer loop continues.

This is an important interview concept.
-----------------------------------------

## 6. Where are nested loops used?
Some practical applications include:
- Pattern programming.
- Multiplication tables.
- Matrix operations.
- Working with rows and columns.
- Comparing items from two collections.

--------------------------------------------------

# Lesson 6 – Part 5: Pattern Programming

## 1. What is pattern programming?
Pattern programming means using loops to print shapes or designs in the output.

For example:
```text
*
* *
* * *
* * * *
* * * * *
```

We use nested loops to create these patterns.

## 2. Right-angle star triangle

code:
```python
for i in range(1, 6):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
```
Output:
```text
*
* *
* * *
* * * *
* * * * *
```

How does it works?

| Outer loop(i) | Inner loop runs | Stars printed |
| :------------ | --------------: | :------------ |
| 1 | 1 time | * |
| 2 | 2 times | * * |
| 3 | 3 times | * * * |
| 4 | 4 times | * * * * |
| 5 | 5 times | * * * * * |

The important condition is:

`range(1, i + 1)`

It makes the inner loop run one more time for every new row.

## 3. Inverted right-angle tringle

Code:
```python
for i in range(5, 0, -1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
```
Output:
```text
* * * * *
* * * *
* * *
* *
*
```
Here, the outer loop counts backwards from 5 to 1.

## 4. Number triangle

Code:
```python
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
```
Output:
```text
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5
```
Notice that we're printing j, not i.

## 5. Repeated number triangle
Code:
```python
for i in range(1, 6):
    for j in range(1, i + 1):
        print(i, end=" ")
    print()
```
Output:
```text
1
2 2
3 3 3
4 4 4 4
5 5 5 5 5
```

Difference:
- Printing j gives increasing numbers in each row.
- Printing i repeats the same number in each row.

## 6. Pyramid star pattern

Code:
```python
for i in range(1, 6):
    for space in range(5 - i):
        print(" ", end="")

    for star in range(1, 2 * i):
        print("*", end="")

    print()
```
Output:
```text
    *
   ***
  *****
 *******
*********
```
This pattern uses two inner loops:

1. First loop prints spaces.
2. Second loop prints stars.

The spaces position the stars in the center.
































