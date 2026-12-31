roll = 17 # Defaut Variable

def print_number():
    # roll = 3 # Local variable
    global roll # Global Variable
    roll += 3
    print(roll)

print_number()
print(roll)