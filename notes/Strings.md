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

# Topic 2: String Methods

## 1. What are String Methods?

String methods are built-in functions that Python provides to perform operations on strings.

For example, imagine you have:
```python
name = "python"
```
You want to convert it into uppercase.

Without a string method, you would have to manually convert every character.

Python makes this easy:
```python
name = "python"

print(name.upper())
```

output:
```text
PYTHON
```

Here:
- name is the string variable.
- .upper() is a string method.
- It returns a new string with uppercase characters.

__Syntax:__
```python
string.method()
```
Let's explore the most useful methods.

---

## 2. Case Conversion Methods

These methods change the letter casing of a string.

### A. upper() – Convert to uppercase

```python
name = "hello python"

print(name.upper())
```
Output:
```text
HELLO PYTHON
```

Use case: Converting user input into a consistent uppercase format.

---

### B. lower() – Convert to lowercase

```python
name = "HELLO PYTHON"

print(name.lower())
```
Output:
```text
hello python
```

Use case: Comparing user input without worrying about uppercase or lowercase differences.

---

### C. capitalize() – Capitalize the first character

```python
name = "hello python"

print(name.capitalize())
```
Output:
```text
Hello python
```

Notice that only the first character is capitalized.

---

### D. title() – Capitalize the first letter of each word

```python
name = "welcome to python programming"

print(name.title())
```
Output:
```text
Welcome To Python Programming
```

---

### E. swapcase() – Reverse letter casing

```python
name = "Hello PYTHON"

print(name.swapcase())
```
Output:
```text
hELLO python
```

---

## 3. Removing Spaces

This is very important when working with user input, login forms, and APIs.

Imagine a user enters their name with unwanted spaces:

```python
name = "   Ashu   "

print(name)
```
Output:
```text
   Ashu
```

Python provides three useful methods.

### A. strip() – Remove spaces from both ends
```python
name = "   Ashu   "

print(name.strip())
```
Output:
```text
Ashu
```

---

### B. lstrip() – Remove spaces from the left

```python
name = "   Ashu   "

print(name.lstrip())
```
Output:
```text
Ashu   
```

---

### C. rstrip() – Remove spaces from the right

```python
name = "   Ashu   "

print(name.rstrip())
```
Output:
```text
   Ashu
```

---

Real-world example:

```python
email = "   test@gmail.com   "

clean_email = email.strip().lower()

print(clean_email)
```

Output:

```text
test@gmail.com
```

This is a common way to normalize user input before processing it.

---

## 4. Replacing Text – replace()

The replace() method replaces one piece of text with another.

Syntax:
```python
string.replace(old, new)
```

Example:
```python
message = "I love Java"

new_message = message.replace("Java", "Python")

print(new_message)
```
Output:
```text
I love Python
```

Another Example:
```python
message = "hello hello hello"

print(message.replace("hello", "Hi"))
```
Output:
```text
Hi Hi Hi
```

**Replace with a limit**

You can also control how many replacements Python performs.
```python
message = "apple apple apple"

print(message.replace("apple", "mango", 1))
```
Output:
```text
mango apple apple
```

The 1 means replace only the first occurrence.

Real-world use: Replacing unwanted text, correcting formatting, or cleaning user input.

---

## 5. Splitting Strings – split()

This is one of the most useful string methods.

The split() method divides a string into a list.

```python
message = "Python is easy to learn"

result = message.split()

print(result)
```
Output:
```text
['Python', 'is', 'easy', 'to', 'learn']
```

Notice something important: The result is a list, not a string.

-----

__Split using a comma__

```python
fruits = "apple,banana,mango,orange"

result = fruits.split(",")

print(result)
```
Output:
```text
['apple', 'banana', 'mango', 'orange']
```

__Split using a hyphen__

```python
date = "18-12-2026"

result = date.split("-")

print(result)
```
Output:
```text
['18', '12', '2026']
```

**Real-world use:** Processing CSV-like text, separating names, parsing input, and extracting data.

--------

## 6. Joining Strings – join()
Now let's understand the opposite of `split()`.
- `split()` converts a string into a list.
- `join()` combines strings from an iterable into one string.

Example:
```python
words = ["Python", "is", "easy"]

result = " ".join(words)

print(result)
```
Output:
```text
Python is easy
```

Here, " " means Python should put a space between each word.

-----

## 7. Finding Text – find() and index()

Both methods help you find the position of a substring.

### A. find()

```python
message = "I love Python programming"

print(message.find("Python"))
```
Output:
```text
7
```

Why 7?

Because the letter P in Python is at index 7.

What happens if the text doesn't exist?

```python
message = "I love Python"

print(message.find("Java"))
```

Output:
```text
-1
```

`find()` returns `-1` when it cannot find the text.

---

### B. index()

```python
message = "I love Python"

print(message.index("Python"))
```

Output:
```text
7
```

But there is an important difference:

```python
message = "I love Python"

print(message.index("Java"))
```
Output:
```text
ValueError: substring not found
```

Developer tip: Use find() when you want to check whether text exists without handling an exception.

-----

## 8. Counting Text – count()

The count() method tells you how many times a substring appears.

```python
message = "python is easy and python is powerful"

print(message.count("python"))
```
Output:
```text
2
```

__Real-world use:__ Counting words, characters, or occurrences of particular text.

----

## 9. Checking the Beginning and Ending

Two useful methods:

### A. startswith()

Checks whether a string starts with particular text.

```python
filename = "python.py"

print(filename.startswith("python"))
```
Output:
```text
True
```

Example:

```python
website = "https://example.com"

print(website.startswith("https://"))
```
Output:
```text
True
```

---

### B. endswith()
Checks whether a string ends with particular text.

```python
filename = "index.py"

print(filename.endswith(".py"))
```


Output:
```text
True
```


__Real-world use:__ Checking file extensions before processing files.

------

## 10. Checking String Content – is Methods

Python provides several methods that return either True or False.

| Method | What it checks | Example |
| ------ | -------------- | ------- |
| isalpha() | Only alphabetic characters | "Python".isalpha() → True |
| isdigit()	| Only digits | "123".isdigit() → True" |
| isalnum() | Only letters and digits | "Python123".isalnum() → True" |
| isspace() | Only whitespace | "   ".isspace() → True" |
| islower() | All cased letters are lowercase | "python".islower() → True" |
| isupper()	| All cased letters are uppercase | "PYTHON".isupper() → True" |
| istitle()	| Title-case formatting	| """Hello World"".istitle() → True" |

----

## 11. Important Concept: Strings Are Immutable

Remember what we discussed in the previous topic?

Python strings are immutable.

That means you cannot directly modify an existing string.

For Example:

```python
name = "Python"

name[0] = "J"

print(name)
```
This produces:
```text
TypeError: 'str' object does not support item assignment
```

But you can create a new string:

```python
name = "Python"

name = "J" + name[1:]

print(name)
```
Output:
```text
Jython
```

Here, Python creates a new string and assigns it to the variable name.

__Remember:__ String methods such as upper(), lower() and replace() return new strings. They don't modify the original string.