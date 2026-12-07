


def pattern(n):
   x = 64
   for i in range(1,n+1):
      for j in range(x+i,x+i+1):
         print(chr(j)*i,end=" ")
      print("\n")

pattern(5)

# A

# BB

# CCC

# DDDD

# EEEEE

