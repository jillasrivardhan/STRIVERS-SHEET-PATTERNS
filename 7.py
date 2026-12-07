
def pattern(n):
   for i in range(1,n+1):
      for j in range(1,2):
         print(" "*(n-i) + "*"*(i*2-1), end=" ")
      print("\n")
pattern(3)

#     *
#    ***
#   *****
#  *******
# *********