


def pattern(n):
   x=65
   for i in range(n, 0, -1):
      for j in range(x,x+i):
         print(chr(j),end=" ")
      print("\n")
pattern(5)

# ABCDE

# ABCD

# ABC

# AB

# A