'''
18+ -> You can vote
18- -> You can't vote
'''

'''
Comparision Opertors:

> : Greated than
< : Less than
== : If both the values are smae
!= : If both the values are not same
>= : If first value is greater (more) than or similar to the second value
<= : If first value is less than or similar to the second value

'''

age = int(input("Enter your age: "))

# if age > 17:
if age >= 18:
    # This runs when the codition is true in if statement
    print("You can vote!")
else:
    # This runs when the codition in if is not matched
    print("You cannot vote!")