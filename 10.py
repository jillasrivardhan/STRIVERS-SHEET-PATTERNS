def pattern(n):

    # Upper pyramid
   for i in range(n):
      for j in range(i + 1):
         print("*", end="")
      print("\n")

   # lower pyramid
   for i in range(n-1, 0, -1):
      for j in range(i):
         print("*", end="")
      print("\n")


pattern(4)

# *

# **

# ***

# ****

# *****

# ****

# ***

# **

# *