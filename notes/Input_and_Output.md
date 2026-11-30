# Lesson 3: Input and Output

## 1. The `print()` function

The `print()` function displays information on the screen.

``` python
print("Hello Python")
print(100)
print(10 + 20)
print("My age is", 25)
```

Output:

``` text
Hello Python
100
30
My age is 25
```

### Printing multiple values

You can print multiple values using commas:

``` python
name = "Ashu"
age = 25
city = "Bhubaneswar"

print(name, age, city)
```

Output:

``` text
Ashu 25 Bhubaneswar
```

By default, Python separates multiple arguments with a space.

### The `sep` parameter

`sep` controls the separator between multiple values.

``` python
print("Python", "Java", "JavaScript", sep=" | ")
```

Output:

``` text
Python | Java | JavaScript
```

Another example:

``` python
print(2026, 11, 30, sep="-")
```

Output:

``` text
2026-11-30
```

### The `end` parameter

By default, `print()` adds a new line after displaying output. You can
change this using `end`.

``` python
print("Hello", end=" ")
print("World")
```

Output:

``` text
Hello World
```

**Remember:** - `sep` controls separation between values. - `end`
controls what is printed at the end of a print statement.

------------------------------------------------------------------------

## 2. The `input()` function

The `input()` function takes information from the user.

Syntax:

``` python
variable = input("Enter something: ")
```

Example:

``` python
name = input("Enter your name: ")
print("Welcome", name)
```

If the user enters `Ashu`, the output is:

``` text
Welcome Ashu
```

The program pauses at `input()` until the user enters a value.

------------------------------------------------------------------------

## 3. Important: `input()` always returns a string

This is one of the most important concepts in Python.

``` python
age = input("Enter your age: ")
print(type(age))
```

Even if you enter `25`, the output is:

``` text
<class 'str'>
```

### The common input problem

``` python
a = input("Enter first number: ")
b = input("Enter second number: ")

print(a + b)
```

If you enter `10` and `20`, the output is `1020`, because Python joins
two strings instead of adding numbers.

### The solution: type casting

Convert the input into integers using `int()`:

``` python
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(a + b)
```

If the inputs are `10` and `20`, the output is:

``` text
30
```

Use `float()` when you need decimal numbers:

``` python
price = float(input("Enter product price: "))

print(price)
print(type(price))
```

------------------------------------------------------------------------

## 4. Taking different types of input

### Integer input

``` python
age = int(input("Enter your age: "))
print(age)
```

### Float input

``` python
salary = float(input("Enter your salary: "))
print(salary)
```

### String input

``` python
name = input("Enter your name: ")
print(name)
```

### Boolean input

`input()` does not automatically convert text into a boolean. You can
compare the entered text:

``` python
answer = input("Are you a student? ")
is_student = answer.lower() == "yes"

print(is_student)
```

If the user enters `yes`, the output is `True`.

------------------------------------------------------------------------

## 5. Printing variables using f-strings

An f-string is a convenient way to insert variables inside strings.

Syntax:

``` python
f"Some text {variable}"
```

Example:

``` python
name = "Ashu"
age = 25

print(f"My name is {name}")
print(f"My age is {age}")
```

Output:

``` text
My name is Ashu
My age is 25
```

You can also perform calculations inside f-strings:

``` python
a = 10
b = 20

print(f"Sum is {a + b}")
```

Output:

``` text
Sum is 30
```

### Why use f-strings?

``` python
name = "Ashu"
age = 25

# Method 1
print("My name is", name, "and age is", age)

# Method 2
print("My name is " + name + " and age is " + str(age))

# Method 3
print(f"My name is {name} and age is {age}")
```

All three work, but f-strings are usually easier to read and maintain.

------------------------------------------------------------------------

## 6. String formatting

Python provides formatting options for displaying numbers.

### Decimal formatting

``` python
price = 99.98765

print(f"Price: {price:.2f}")
```

Output:

``` text
Price: 99.99
```

`.2f` means display two digits after the decimal point.

### Percentage formatting

``` python
marks = 85

print(f"Percentage: {marks}%")
```

Output:

``` text
Percentage: 85%
```

### Thousands separator

``` python
salary = 500000

print(f"Salary: {salary:,}")
```

Output:

``` text
Salary: 500,000
```

------------------------------------------------------------------------

## 7. Practical example: simple calculator

``` python
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print(f"Addition: {num1 + num2}")
print(f"Subtraction: {num1 - num2}")
print(f"Multiplication: {num1 * num2}")
print(f"Division: {num1 / num2}")
```

Example input:

``` text
Enter first number: 20
Enter second number: 10
```

Output:

``` text
Addition: 30.0
Subtraction: 10.0
Multiplication: 200.0
Division: 2.0
```

**Note:** This basic calculator raises an error if the second number is
zero. We'll learn how to handle such situations in the
exception-handling lesson.

------------------------------------------------------------------------

## 8. More useful input/output examples

### Example A: Personal information program

``` python
name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")
salary = float(input("Enter your salary: "))

print("\\n===== USER DETAILS =====")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Salary: ₹{salary:,.2f}")
```

### Example B: Calculate a shopping bill

``` python
product = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity

print("\\n===== BILL =====")
print(f"Product: {product}")
print(f"Price: ₹{price:.2f}")
print(f"Quantity: {quantity}")
print(f"Total: ₹{total:.2f}")
```

### Example C: Calculate age next year

``` python
name = input("Enter your name: ")
age = int(input("Enter your age: "))

next_year_age = age + 1

print(f"Hello {name}!")
print(f"Next year you will be {next_year_age} years old.")
```

------------------------------------------------------------------------

## 9. Common mistakes beginners make

### Mistake 1: Forgetting type conversion

Incorrect for numeric addition:

``` python
a = input("Enter number: ")
b = input("Enter number: ")

print(a + b)
```

If the inputs are `10` and `20`, the output is `1020`.

Correct:

``` python
a = int(input("Enter number: "))
b = int(input("Enter number: "))

print(a + b)
```

### Mistake 2: Incorrect quotation marks

Incorrect:

``` python
print("Hello)
```

Correct:

``` python
print("Hello")
```

### Mistake 3: Converting invalid text to a number

``` python
age = int(input("Enter age: "))
```

If the user enters `hello`, Python raises a `ValueError`.

We'll learn how to handle this safely in the exception-handling lesson.

### Mistake 4: Forgetting that input pauses the program

``` python
name = input("Enter name: ")
```

Python waits for the user to provide input before moving to the next
statement.

------------------------------------------------------------------------

# 10. Interview questions with answers

### Q1. What is the difference between `print()` and `input()`?

**Answer:** - `print()` displays information. - `input()` accepts
information from the user.

### Q2. What does `input()` return?

**Answer:** It always returns a string (`str`), even when the user
enters a number.

### Q3. What is an f-string?

**Answer:** An f-string is a formatted string that allows us to insert
variables and expressions directly inside strings using curly braces.

### Q4. What is the difference between `sep` and `end` in `print()`?

**Answer:** - `sep` specifies the separator between multiple
arguments. - `end` specifies what is printed after the output.

### Q5. What is type conversion in input?

**Answer:** It means converting user input from a string into another
type, such as `int` or `float`.

Example:

``` python
age = int(input("Enter age: "))
```

### Q6. What is the difference between these two statements?

``` python
print("Hello")
print("World")
```

And:

``` python
print("Hello", end=" ")
print("World")
```

**Answer:** The first displays the words on separate lines. The second
displays them on the same line separated by a space.

### Q7. What happens if we convert `"hello"` into an integer?

**Answer:** Python raises a `ValueError` because `"hello"` is not a
valid integer representation.

------------------------------------------------------------------------

## 11. Quick revision

  Concept     Purpose
  ----------- ----------------------------
  `print()`   Display output

  `input()`   Accept user input

  `sep`       Separate printed values

  `end`       Control ending character

  `int()`     Convert to integer

  `float()`   Convert to decimal

  `f""`       Format strings

  `\n`        New line
  
  `:.2f`      Display two decimal places

------------------------------------------------------------------------