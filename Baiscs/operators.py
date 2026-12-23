"""

Arithmetic Operators:

+ : Addition
- : Subtraction
* : Multiplication
/ : Division
// : Floor Division
% : Modulus
** : Exponentiation

"""

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# print(type(a))

# print(a, " + ", b, " = ", a + b)
print(f"{a} + {b} = {a+b}")
print(f"{a} - {b} = {a-b}")
print(f"{a} * {b} = {a*b}")
print(f"{a} / {b} = {a/b}")
print(f"{a} // {b} = {a//b}")
print(f"{a} % {b} = {a%b}")
print(f"{a} ** {b} = {a**b}")

# Example for exponentional: 2, 3 : 2^3 = 8

"""

Assignment Operators:

+= : Addition
-= : Subtraction
*= : Multiplication
/= : Division
//= : Floor Division
%= : Modulus
**= : Exponentiation

"""

c = 1

print("Assignment Opertaors: ")

# a = 2
c += a # c = 3
print(f"{a} += {c} = {c}")

c -= a # 3-2 = 1 (c = 1)
print(f"{a} -= {c} = {c}")

c *= a # 1*2 = 2 (c = 2)
print(f"{a} *= {c} = {c}")

c /= a # 2/2 = 1 (c = 1)
print(f"{a} /= {c} = {c}")

c //= a # 1//2 = 0 (c = 0)
print(f"{a} //= {c} = {c}")

c %= a # 0%2 = 0 (c = 0)
print(f"{a} %= {c} = {c}")

c **= a # 0**2 = 0 (c = 0)
print(f"{a} **= {c} = {c}")