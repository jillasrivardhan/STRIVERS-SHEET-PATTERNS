n = 5

for i in range(1, n+1):

    # Left side
    for j in range(1, i+1):
        print(j, end="")

    # Spaces in the middle
    for j in range(1, 2*(n-i)+1):
        print(" ", end="")

    # Right side
    for j in range(i, 0, -1):
        print(j, end="")

    print()

# 1        1
# 12      21
# 123    321
# 1234  4321
# 1234554321