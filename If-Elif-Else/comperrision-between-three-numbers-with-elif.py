'''
Priority:
1. If
2. Else If (Written as elif)
3. Else
'''


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b:
    if a > c:
        print(f"{a} is the biggest")
    else:
        print(f"{c} is the biggest")

elif b > c:
    print(f"{b} is the biggest")

else:
    print(f"{c} is the biggest")