# Lesson 5: Conditional Statements

## Real-world examples:
- If age is 18 or above -> Allow voting.
- If marks are 40 or above -> Pass
- If password is correct -> Login successful.
- If balance is insufficient -> Payment failed.

## 1. What are conditional statements?
-  Conditional statements allow a program to execute different blocks of code depending on whether a condition is `True` or `False`.

Python provides:
1. if
2. if-else
3. if-elif-else
4. Nested if
5. Short-hand if
6. Ternary operator

## 2. The `if` statement
* The if statement executes code only when a condition is true.
Syntax:
```python
if condition:
    # Code executes if condition is True
```
Example:
```python
age = 20

if age >= 18:
    print("You are eligible to vote")
```
Output:
```text
You are eligible to vote
```

>How does it work?

>> Check condition age >= 18

>> Is condition True?

>> if True Execute print() || if False skip the block
-----------

Another Example:
```python
temperature = 35

if temperature > 30:
    print("It's hot outside")
```
Output:
```text
It's hot outside
```

**Important: Indentation**
Python uses indentation (spaces at the beginning of a line) to identify which statements belong to a block.

Correct:
```python
age = 20

if age >= 18:
    print("Adult")
```

Incorrect:
```python
age = 20

if age >= 18:
print("Adult")
```

The second example raises an `IndentationError`.

**Remember:** Use four spaces for standard Python indentation.

## 3. The `if-else` statement
What happens if the condition is false?

We use `else` to execute another block of code.

Syntax:
```python
if condition:
    # If True
else:
    # If False
```
Example:
```python
age = 16

if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")
```
Output:
```text
You are not eligible to vote
```

Another example:
```python
number = 7

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")
```
Output:
```text
Odd number
```
Understand the even and odd logic
- Even numbers are divisible by 2.
- Odd numbers leave a remainder of 1 when divided by 2.
- `%` gives us the remainder.
For example:
```python
print(10 % 2)  # 0
print(7 % 2)   # 1
```

## 4. The if-elif-else statement
What if we have more than two possible conditions?

We use elif, which means "else if".

Syntax:
```python
if condition1:
    # Code 1
elif condition2:
    # Code 2
elif condition3:
    # Code 3
else:
    # Default code
```
Example: Student grading system.
```python
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Fail")
```
Output:
```text
Grade B
```
### How Python checks conditions
Python checks conditions from top to bottom.

As soon as one condition is true, its block executes and the remaining conditions are skipped.

Let's visualize:
>                   marks >= 90

>>  True -> Grade A  |--------------| False🔽

>                   marks >= 75

>>  True -> Grade B |--------------| False🔽

>                   marks >= 60

>>  True -> Grade C |--------------| False🔽

>                   marks >= 40

>>  True -> Grade D |--------------| False🔽

>                   else -> Fail

---------------
**Important:** Order matters! Always check higher grade boundaries first in this example.

## 5. Nested if statements
A nested if means putting one if statement inside another if statement.

Example:
```python
age = 25
has_id = True
if age >= 18:    
    if has_id:        
        print("Entry allowed")    
    else:        
        print("ID required")
else:    
    print("You are underage")
```

Output:
```text
Entry allowed
```

How does it work?
1. First, Python checks whether age is 18 or above.
2. If true, it checks whether the person has an ID.
3. If both conditions are satisfied, entry is allowed.
Nested conditions are useful when a second decision depends on the first decision.

## 6. Short-hand if statement
Python also allows us to write a simple `if` statement in one line.

Example:
```python
age = 20
if age >= 18: print("Adult")
```

Output:
```text
Adult
```

This is useful for very short statements, but use normal multi-line if blocks when they improve readability.

## 7. Ternary operator (short-hand if-else)
The ternary operator allows you to write an `if-else` expression in one line.

Syntax:
```python
value_if_true if condition else value_if_false
```

Example:
```python
age = 20
result = "Adult" if age >= 18 else "Minor"
print(result)
```

Output:
```text
Adult
```

Another example:
```python
number = 10
result = "Even" if number % 2 == 0 else "Odd"
print(result)
```

Output:
```text
Even
```

## 8. Combining conditions with logical operators
Remember Lesson 4?

You learned:
- and
- or
- not
Now let's use them with conditional statements.
### Example A: Using AND
Both conditions must be true.
```python
age = 22
marks = 75
if age >= 18 and marks >= 60:    
    print("Eligible")
else:    
    print("Not eligible")
```

### Example B: Using OR
At least one condition must be true.
```python
is_admin = False
is_manager = True
if is_admin or is_manager:    
    print("Access granted")
else:    
    print("Access denied")
```

### Example C: Using NOT
Reverses a boolean condition.
```python
is_raining = False
if not is_raining:    
    print("Let's go outside")
else:    
    print("Stay inside")
```

## 9. Real-world practical programs
### Program 1: Positive, negative or zero
```python
number = int(input("Enter a number: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")
```

### Program 2: Largest of two numbers
```python
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print(f"{a} is greater")
elif b > a:
    print(f"{b} is greater")
else:
    print("Both numbers are equal")
```
### Program 3: Simple login system
```python
username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "12345":
    print("Login successful")
else:
    print("Invalid username or password")
```
### Program 4: Electricity bill calculation
For practice, let's use these sample rates:

| Units consumed | Rate per unit |
| -------------- | :-----------: |
| First 100 units | ₹5 |
| Next 100 units | ₹7 |
| Above 200 units | ₹10 |

```python
units = int(input("Enter electricity units: "))

if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = (100 * 5) + ((units - 100) * 7)
else:
    bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)

print(f"Electricity bill: ₹{bill}")
```
These are illustrative rates, not actual electricity tariff rates.