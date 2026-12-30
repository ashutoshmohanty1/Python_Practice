# string format

# code:
# age = 36
# #This will produce an error:
# txt = "My name is John, I am " + age
# print(txt)

# output:
# TypeError: can only concatenate str (not "int") to str

# ---------------------------------------

# F-Strings
# Create an f-string

# code:
age = 36
txt = f"My name is John, I am {age}"
print(txt)

# output:
# My name is John, I am 36

print()
# --------------------------------------

# Placeholders and Modifiers
# Add a placeholder for the price variable

# code:
price = 59
txt = f"The price is {price} dollars"
print(txt)

# output:
# The price is 59 dollars

print()
# ------------------------------------------------

# Display the price with 2 decimals

# code:
price = 59
txt = f"The price is {price:.2f} dollars"
print(txt)

# output:
# The price is 59.00 dollars

print()
# -----------------------------------------------

# Perform a math operation in the placeholder, and return the result

# code:
txt = f"The price is {20 * 59} dollars"
print(txt)

# output:
# The price is 1180 dollars

print()
# ------------------------------------------------




