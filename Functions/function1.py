"""
There are main 4 types of functions
1. No argument No return type
2. With argument No return type
3. No argument With return type
4. With argument With return type


you have to declare the function with def keyword
"""

# No argument No return type

# def additon(): # declareation of the function
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))

#     add = a + b
#     print("Addition: ", add)

# additon() # calling of the function

# With argument No return type

def substraction(a, b):
    sub = a - b
    print("Substraction: ", sub)

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

substraction(num1, num2)