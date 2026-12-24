"""
Total subjects: IIS, Python, English, Maths, Chemistry
We will get all the marks out of 70

More than 85% -> Grade A
60 - 84% -> Grade B
40 - 59% -> Grade C
Less than 40% -> Fail
"""


'''
Logical Operator:

and -> Checks if both the value matches
or -> Checks if atleast one value matches
not -> Reverse the condition

'''

iis = int(input("Enter yout IIS marks: "))
python = int(input("Enter yout Python marks: "))
english = int(input("Enter yout English marks: "))
maths = int(input("Enter yout Maths marks: "))
chemistry = int(input("Enter yout Chemistry marks: "))

total = iis + python + english + maths + chemistry
percentage = total / 3.5
print(f"{percentage:.2f}")

if percentage >= 85:
    print("Grade A")

elif percentage >= 60 or percentage < 85:
    print("Garde B")

elif percentage >= 40 or percentage < 60:
    print("Grade C")

else:
    print("Fail! Better luck this winter")