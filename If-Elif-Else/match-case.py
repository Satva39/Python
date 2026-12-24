day_number = int(input("Enter day number (1-7): "))

# if day_number == 1:
#     print("Monday")

# elif day_number == 2:
#     print("Tuesday")

# elif day_number == 3:
#     print("Wednesday")

# elif day_number == 4:
#     print("Thursday")

# elif day_number == 5:
#     print("Friday")

# elif day_number == 6:
#     print("Saturday")

# elif day_number == 7:
#     print("Sunday")

# else:
#     print("Please enter valid day number.")

match day_number:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")

    case _:
        print("Please enter valid day number(1-7).")