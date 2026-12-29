# Store a username and password in variables. Ask the user to enter their credentials.
# - Both correct → Login successful.
# - Username incorrect → Invalid username.
# - Password incorrect → Invalid password.

name = "admin"
pwd = "admin123"

def login(user, password):
    user = input("Enter your username: ")
    if user != name:
        return print("Invalid username")
    else:
        password = input("Enter your password: ")

        if password != pwd:
            return print("Invalid password")
        else:
            return print("Login successful")


login(name,pwd)
