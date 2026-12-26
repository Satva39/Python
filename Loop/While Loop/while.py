"""
first value in range function is starting value and the the second value is ending value
Starting value: 1
Ending value: 5
Loop: 1, 2, 3, 4, 5
Default starting value is 0

"""

# i = 1
# while i <= 5:
#     print(i)
#     i += 1

# i = 5
# while i >= 1:
#     print(i)
#     i -= 1


# i = 1
# while i <= 5:
#     print(i)
#     i += 2

# i = 5
# while i >= 1:
#     print(i)
#     i -= 2

starting_value = int(input("Enter starting value: "))
ending_value = int(input("Enter ending value: "))

i = starting_value
while i <= ending_value:
    print(i)
    i += 1