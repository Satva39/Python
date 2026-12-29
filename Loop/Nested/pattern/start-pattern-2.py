"""
We have to make a pattern just like this:


*
* *
* * *
* * * *
* * * * *

"""

# for i in range(1, 6):
#     for j in range(1, i + 1):
#         print(f"{i},{j} | ", end=" ")
#     print("\n")

for i in range(1, 6):
    for j in range(1, i + 1):
        print(" * ", end=" ")
    print("\n")
