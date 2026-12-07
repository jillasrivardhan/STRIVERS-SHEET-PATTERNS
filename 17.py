
n = 5

for i in range(1, n+1):

    # Spaces
    for j in range(n-i):
        print(" ", end="")

    # Increasing alphabets
    for j in range(1, i+1):
        print(chr(64+j), end="")

    # Decreasing alphabets
    for j in range(i-1, 0, -1):
        print(chr(64+j), end="")

    print()

#     A
#    ABA
#   ABCBA
#  ABCDCBA
# ABCDEDCBA