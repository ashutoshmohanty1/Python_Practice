# Topic 1: String Indexing and Slicing

## 1. First, what is a String?

A  string is a sequence of characters enclosed in quotes.

In Python, we can create strings using:
- single quotes `' '`
- Double quotes `" "`
- Triple quotes `''' '''` or `""" """`

Example:
```python
name = "Python"
city = 'India'
message = """Welcome to Python"""
```

**Important:**  Python strings are immutable. This means once a string is created, you cannot directly change its individual characters. We'll understand this in detail later.

---------------------

## 2. What is String Indexing?

String indexing means accessing an individual character from a string using its position.

Let's understand with a real example.
```python
language = "PYTHON"
```

Each character has an index (position).
![indexing](../images/string-indexing.jpg)

### A. Positive Indexing
```python
language = "PYTHON"

print(language[0])
print(language[1])
print(language[2])
print(language[3])
```
Output:
```text
P
Y
T
H
```
Explanation:

| Code | Result |
| :--- | -----: |
| language[0] | P |
| language[1] | Y |
| language[2] | T |
| language[3] | H |
| language[4] | O |
| language[5] | N |

Remember: Python indexing starts at 0.

----------------------------

### B. Negative Indexing

What if you want to access a character from the end of a string?

Python provides negative indexing.

```python
language = "PYTHON"

print(language[-1])
print(language[-2])
print(language[-3])
print(language[-4])
```
Output:
```text
N
O
H
T
```

Explanation:

| Code | Result |
| :--- | -----: |
| language[-1] | N |
| language[-2] | O |
| language[-3] | H |
| language[-4] | T |

__Real-world use:__ Negative indexing is useful when you want the last character of a filename, word, or other string without knowing its length.

Example:
```python
filename = "image.jpg"

print(filename[-1])
```
Output: 
`g`

-----------------------------

## 3. What is String Slicing?

Now lets understand slicing.

String slicing means extracting a portion of a string.

Suppose:
```python
language = "PYTHON"
```

You want only `"PYT"` from this string.

You can use slicing:

```python
print(language[0:3])
```
Output:
`PYT`

__Slicing syntax__
`string[start:end]`

- `start`: Index where extraction begins.
- `end`: Index where extraction stops (not included).

This is very important: The ending index is excluded.

![Example](../images/string-Example.jpg)

More slicing examples

```python
language = "PYTHON"

print(language[0:2])
print(language[1:4])
print(language[2:5])
print(language[0:6])
```
Output:
```text
PY
YTH
THO
PYTHON
```

---------------------------

## 4. Slicing with omitted start and end
Python gives us shortcuts.

### A. Start from the beginning
```python
language = "PYTHON"

print(language[:3])
```
Output:
```text
PYT
```
When you don't provide a starting index, Python automatically starts from `0`.

------------------------------

### B. Go until the end
```python
language = "PYTHON"

print(language[2:])
```
Output:
```text
THON
```

When you don't provide an ending index, Python goes until the end.

-----------------------------

### C. Get the complete string
```python
language = "PYTHON"

print(language[:])
```
Output:
```text
PYTHON
```

------------------------------

## 5. Slicing with Step
This is another important concept.

Syntax:
```python
string[start:end:step]
```

The `step` tells Python how many positions to move each time.

Example:
```python
language = "PYTHON"

print(language[::1])
print(language[::2])
print(language[::3])
```
Output:
```text
PYTHON
PTO
PH
```

Explanation:
- `::1` → Take every character.
- `::2` → Take every second character.
- `::3` → Take every third character.

Reverse a string using slicing

Look at this:
```python
language = "PYTHON"

print(language[::-1])
```
Output:
```text
NOHTYP
```

Why?
Because `-1` tells Python to move backwards through the string.

We'll explore reversing strings in more detail later in this lesson.

---------------------------------

## 6. Common mistakes beginners make
### Mistake 1: Starting index from 1
```python
name = "Python"

print(name[1])
```
Output: y, not P.

Remember, indexing starts from zero.

### Mistake 2: Accessing an invalid index
```python
name = "Python"

print(name[10])
```
Output:
```text
IndexError: string index out of range
```
There are only six characters, so index 10 doesn't exist.

### Mistake 3: Forgetting that the ending index is excluded
```python
name = "Python"

print(name[0:3])
```
Output:
```text
Pyt
```
Not `Pyth`.

--------------------------------------------




