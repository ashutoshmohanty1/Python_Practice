# Lesson 4: Python Operators

## 1. What are operators?
- Operators are special symbols or keywords used to perform operations on values and variables.

Example:
```python
a = 10
b = 5

print(a + b)  # 15
```
>Here:
    >>a and b are operands.
    >>+ is an operator.

- Python has several types of operators.
---------------

## 2. Arithmetic operators
* Arithmetic operators perform mathematical calculations.

| Operator | Meaning | Example | Result |
| -------- | ------- | ------- | :----: |
| + | Addition | 10 + 5 | 15 |
| - | Subtraction | 10 - 5 | 5 |
| * | Multiplication | 10 * 5 | 50 |
| / | Division | 10 / 5 | 2.0 |
| // | Floor division | 11 // 2 | 5 |
| % | Modulus (remainder) | 11 % 2 | 1 |
| ** | Power | 2 ** 3 | 8 |

Example program:
```python
a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Remainder:", a % b)
print("Power:", a ** b)
```

Output:
```text
Addition: 13
Subtraction: 7
Multiplication: 30
Division: 3.3333333333333335
Floor Division: 3
Remainder: 1
Power: 1000
```

**Important:** `/` returns a floating-point result, while `//` rounds down to the nearest whole number.

For example:
```python
print(7 / 2)    # 3.5
print(7 // 2)   # 3
print(-7 // 2)  # -4
```
-------------------------
## 3. Assignment operators
- Assignment operators assign or update values in variables.

| Operator | Example | Same as |
| -------- | ------- | :-----: |
| = | x = 10 | Assign 10 |
| += | x += 5 | x = x + 5 |
| -= | x -= 5 | x = x - 5 |
| *= | x *= 2 | x = x * 2 |
| /= | x /= 2 | x = x / 2 |
| //= | x //= 2 | x = x // 2 |
| %= | x %= 3 | x = x % 3 |
| **= | x **= 2 | x = x ** 2 |

-----------

Example:
```python
balance = 1000

balance += 500
print(balance)  # 1500

balance -= 200
print(balance)  # 1300

balance *= 2
print(balance)  # 2600
```

**Remember:** `=` assigns a value. `==` compares two values. They are different!
-------------------------

## 4. Comparison operators
Comparison operators compare two values and return either `True` or `False`.

| Operator | Meaning | Example |
| -------- | ------- | :-----: |
| `==` | Equal to | `10 == 10` → `True` |
| `!=` | Not equal to | `10 != 5` → `True` |
| `>` | Greater than | `10 > 5` → `True` |
| `<` | Less than | `10 < 5` → `False` |
| `>=` | Greater than or equal to | `10 >= 10` → `True` |
| `<=` | Less than or equal to | `5 <= 10` → `True` |

Example:
```python
age = 20

print(age == 18)  # False
print(age != 18)  # True
print(age > 18)   # True
print(age < 18)   # False
print(age >= 20)  # True
print(age <= 20)  # True
```

Real-life example:
```python
age = int(input("Enter your age: "))

print(age >= 18)
```
If the age is 20, the output is `True`.

------------

## 5. Logical operators
- Logical operators combine conditions.
- Python has three logical operators:

| Operator | Meaning |
| :------: | :-----: |
| `and` | True when both conditions are true |
| `or` | True when at least one condition is true |
| `not` | Reverses the Boolean result |

### AND operator
- Both conditions must be true.
```python
age = 25
has_id = True

print(age >= 18 and has_id)
# True
```

### OR operator
- At least one condition must be true.
```python
is_student = False
has_discount_card = True

print(is_student or has_discount_card)
# True
```
### NOT operator
- Reverses the result.
```python
is_raining = False

print(not is_raining)
# True
```

Real-life example: Login validation
```python
username = "admin"
password = "12345"

if username == "admin" and password == "12345":
    print("Login successful")
else:
    print("Invalid credentials")
```
-------------

## 6. Membership operators
- Membership operators check whether a value exists inside a sequence, such as a string, list, or tuple.

>There are two membership operators:
* in
* not in

Example with a string:
```python
name = "Python Programming"

print("Python" in name)      # True
print("Java" in name)        # False
print("Java" not in name)    # True
```

Example with a list:

```python
fruits = ["apple", "banana", "mango"]

print("apple" in fruits)       # True
print("orange" in fruits)      # False
```

Real-life example:

```python
allowed_users = ["admin", "ashu", "rahul"]

username = input("Enter username: ")

if username in allowed_users:
    print("Access allowed")
else:
    print("Access denied")
```
--------------

## 7. Identity operators
- Identity operators check whether two variables refer to the same object in memory.

>There are two identity operators:
* is
* is not

Example:
```python
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a == c)  # True
print(a is c)  # False

print(a is b)  # True
```

Why?
- a == c checks whether their values are equal.
- a is c checks whether they are the same object.
- a is b is true because b refers to the same object as a.

**Important interview point:** Use `==` for value comparison and `is` commonly for identity checks such as `value is None`.

```python
result = None

if result is None:
    print("No result found")
```

---

## Ternary Operator

The ternary operator allows you to assign one value if a condition is true, and another if it is false

Example:-

Assign the value "WEEKEND!" if the number is higher than 5, otherwise "Workday":

```python
num = 6

x = "WEEKEND!" if num > 5 else "Workday"

print(x)
```

Output:
```text
WEEKEND!
```

---

## Bitwise Operators

Bitwise operators are used to compare (binary) numbers:

Operator =====> Name =====> Description =====> Example

`&` => `AND` => `Sets each bit to 1 if both bits are 1` => `x & y`

`|` => `OR` => `Sets each bit to 1 if one of two bits is 1` => `x | y`

`^` => `XOR` => `Sets each bit to 1 if only one of two bits is 1` => `x ^ y`

`~` => `NOT` => `Inverts all the bits` => ~x

`<<` => `Zero fill left shift` => Shift left by pushing zeros in from the right and let the leftmost bits fall off => `x << 2`

`>>` => `Signed right shift` => `Shift right by pushing copies of the leftmost bit in from the left, and let the rightmost bits fall off` => `x >> 2`

---

Example:

The & operator compares each bit and set it to 1 if both are 1, otherwise it is set to 0:

```python
# The & operator compares each bit and set it to 1 if both are 1, otherwise it is set to 0
# 6 = 0110
# 3 = 0011
# --------
# 2 = 0010

print(6 & 3)
```
Output:
```text
2
```

The binary representation of 6 is 0110

The binary representation of 3 is 0011

Then the & operator compares the bits and returns 0010, which is 2 in decimal.

---

Example:

The | operator compares each bit and set it to 1 if one or both is 1, otherwise it is set to 0:

```python
# The | operator compares each bit and set it to 1 if one or both is 1, otherwise it is set to 0
# 6 = 0110
# 3 = 0011
# --------
# 7 = 0111

print(6 | 3)
```
Output:
```text
7
```

---

Example:

The ^ operator compares each bit and set it to 1 if only one is 1, otherwise (if both are 1 or both are 0) it is set to 0:

```python
# The ^ operator compares each bit and set it to 1 if only one is 1, otherwise it is set to 0
# 6 = 0110
# 3 = 0011
# --------
# 5 = 0101

print(6 ^ 3)
```
Output:
```text
5
```