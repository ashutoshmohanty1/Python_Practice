'''Q5. Take marks from the user and print:
- 90 or above → Grade A
- 75–89 → Grade B
- 60–74 → Grade C
- 40–59 → Grade D
- Below 40 → Fail'''

mark = int(input("enter your mark: "))
if mark>=90 and mark <=100: print("Grade A")
elif mark>=75 and mark<=89: print("Grade B")
elif mark>=60 and mark<=74: print("Grade C")
elif mark>=40 and mark<=59: print("Grade D")
elif mark>=0 and mark<40: print("Fail")
else: print("Error")