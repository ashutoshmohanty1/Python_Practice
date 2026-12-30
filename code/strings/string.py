#You can use double or single quotes:

# code:
print("Hello")
print('Hello')

# output:
# Hello
# Hello

print()


# code
a = "Hello"
print(a)

# output:
# Hello

# ----------------------------------------
print()

# Multiline Strings

# Multiline using double quotes code:
a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(a)

# output:
# Lorem ipsum dolor sit amet,
# consectetur adipiscing elit,
# sed do eiusmod tempor incididunt
# ut labore et dolore magna aliqua.

print()
# multiline with single quotes code:

a = '''Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua.'''
print(a)

# Output:
# Lorem ipsum dolor sit amet,
# consectetur adipiscing elit,
# sed do eiusmod tempor incididunt
# ut labore et dolore magna aliqua.

# --------------------------------------

print()
# Strings are Arrays

# code:
a = "Hello, World!"
print(a[1])

# Output:
# e

# ------------------------------------------
print()

# Looping Through a String

#code:
for x in "banana":
  print(x)

#output:
# b
# a
# n
# a
# n
# a

# ------------------------------------------
print()

# String Length

# code:
a = "Hello, World!"
print(len(a))

# output:
# 13

# ------------------------------------------
print()

# Check String

# code:
txt = "The best things in life are free!"
print("free" in txt)

# Output:
# True

print()
# Print only if "free" is present:
#code:
txt = "The best things in life are free!"
if "free" in txt:
  print("Yes, 'free' is present.")

# output:
# Yes, 'free' is present.

# --------------------------------------------------
print()
# Check if NOT

# code:
txt = "The best things in life are free!"
print("expensive" not in txt)

# Output:
# True

print()

# code:
txt = "The best things in life are free!"
if "expensive" not in txt:
  print("No, 'expensive' is NOT present.")

# output:
# No, 'expensive' is NOT present.




