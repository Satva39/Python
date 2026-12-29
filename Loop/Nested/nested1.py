'''
\n -> Created a new line
Outer Loop: Works as Row
Inner Lopp: Works as Colum
'''

for i in range(3): # Outer Loop: Works as Row
    for j in range(5): # Inner Lopp: Works as Colum
        print(f"{i},{j} | ", end=" ")
    print("\n")