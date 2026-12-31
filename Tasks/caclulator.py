"""
+ -> Addition
- -> Substraction
* -> Multiplication
/ -> Divistion
// -> Floor Division
% -> Modules
^ -> Exponentional
"""

a = int(input("Enter first number: "))
print(
    "+ -> Addition\n- -> Substraction\n* -> Multiplication\n/ -> Divistion\n// -> Floor Division\n% -> Modules\n^ -> Exponentional"
)
expression = input("\nEnter expression: ")
b = int(input("Enter second number: "))

match expression:
    case "+":
        print(f"Addition: {a+b}")
    case "-":
        print(f"Substraction: {a-b}")
    case "*":
        print(f"Multiplication: {a*b}")
    case "/":
        print(f"Division: {a/b}")
    case "//":
        print(f"Floor Division: {a//b}")
    case "%":
        print(f"Modulus: {a%b}")
    case "^":
        print(f"Exponention: {a**b}")
    case _:
        print("Please enter valid expression")