# Take marks from the user.
# If marks are 40 or above, print "Pass", otherwise print "Fail"

user_mark = int(input("Enter your mark: "))

def pass_or_fail(user_mark: int):
    if  user_mark > 100 or user_mark < 0:
        print("Error: Please enter a valid mark")
    elif user_mark >= 40:
        print("Pass")
    else:
        print("Fail")




pass_or_fail(user_mark)