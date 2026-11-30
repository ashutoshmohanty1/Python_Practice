# Lesson 2: Variables and Data Types #

## 1. What is a variable? ##
- A variable is a named place used to store data in a program.
- Think of a variable as a box containing some information.

### Python example: ###
```
name = "Ashu"
age = 25
city = "Bhubaneswar"

print(name)
print(age)
print(city)
```
Output
```

Ashu
25
Bhubaneswar

```

## 2. Rules for naming variables ##
- Python has some rules for variable names.

| Rule | Example |
| ---- | :-----: |
| Can contain letters | name |
| Can contain numbers | user1 |
| Can contain underscores | user_name |
| Cannot start with a number | 1user ❌ |
| Cannot contain spaces	| user name ❌ |
| Cannot use keywords | class ❌ |

> Correct variable names
```
name = "Ashu"
user_age = 25
total_marks = 90
student1 = "Rahul"
```

> Incorrect variable names
```
1name = "Ashu"       # Invalid
user name = "Ashu"   # Invalid
class = "Python"     # Invalid
```
### Python naming convention ###
- Python generally uses snake_case.
```
first_name = "Ashu"
last_name = "Kumar"
total_price = 500
```

## 3. What are data types? ##
- A data type defines what kind of value a variable stores.
- Python has several built-in data types.

* Today we'll cover the five most important ones.

| Data Type | Type | Example |
| --------- | ---- | :-----: |
| int | Integer numbers | 10, 100, -5 |
| float | Decimal numbers | 10.5, 99.99 |
| str | Text Values | "Hello", "Python" |
| bool | True or False | True, False |
| NoneType | Absence of a value | None |

### A. Integer (int) ###
- An integer is a whole number without a decimal point.

> Examples:
```
age = 25
marks = 90
temperature = -5

print(age)
print(marks)
print(temperature)
```

> Output:
```
25
90
-5
```

### B. Float ###
- A float is a number containing a decimal point.
> Examples:
```
price = 99.99
height = 5.8
percentage = 85.5

print(price)
print(height)
print(percentage)
```
> Output:
```
99.99
5.8
85.5
```

### C. String (str)
- A string represents text.
- Strings can be written using single quotes or double quotes.
```
name = "Ashu"
city = 'Bhubaneswar'
language = "Python"

print(name)
print(city)
print(language)
```
> You can also use triple quotes for multiline strings:
```
message = """
Welcome to Python.
We are learning programming.
"""

print(message)
```

### D. Boolean (bool) ###
- Boolean has only two values:
>> True
>> False
- Notice that the first letter must be capitalized.
> Example:
```
is_student = True
is_married = False

print(is_student)
print(is_married)
```

> Output:
```
True
False
```
* Boolean values are commonly used in conditions.

### E. NoneType ###
- None represents the absence of a value.
> Example:
```
result = None

print(result)
```

> Output:
` None `
* It is useful when a variable has no value yet.

## 4. How to check the data type? ##
- Python provides a built-in function called type().
> Example:
```
name = "Ashu"
age = 25
price = 99.99
is_student = True

print(type(name))
print(type(age))
print(type(price))
print(type(is_student))
```
> Output:
```
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

* Let's practice:
```
x = 100
y = 10.5
z = "Hello"

print(type(x))
print(type(y))
print(type(z))
```
## 5. Multiple variable assignments ##
- Python allows you to assign multiple variables in one line.
```
name, age, city = "Ashu", 25, "Bhubaneswar"

print(name)
print(age)
print(city)
```
* You can also assign the same value to multiple variables:
```
a = b = c = 100

print(a)
print(b)
print(c)
```
## 6. Dynamic typing in Python ##
- Python is dynamically typed.

- This means you don't need to declare a variable's type explicitly. Python determines it from the assigned value.

> Example:
```
x = 10
print(type(x))

x = "Hello"
print(type(x))

x = 10.5
print(type(x))
```
> Output
```
<class 'int'>
<class 'str'>
<class 'float'>
```
* The same variable can hold values of different types at different times.

## 7. Type Casting (Converting data types) ##
- Type casting means converting one data type into another.
> For example:
```
age = "25"

age = int(age)

print(age)
print(type(age))
```
> Output:
```
25
<class 'int'>
```

## 8. Real-world example ##
- Let's create a simple student information program.
```
student_name = "Ashu"
student_age = 25
student_marks = 85.5
is_passed = True

print("Student Information")
print("-------------------")
print("Name:", student_name)
print("Age:", student_age)
print("Marks:", student_marks)
print("Passed:", is_passed)
```
> Output:
```
Student Information
-------------------
Name: Ashu
Age: 25
Marks: 85.5
Passed: True
```
