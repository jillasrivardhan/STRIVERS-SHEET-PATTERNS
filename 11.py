
def pattern(n):
   for i in range(1,n+1):
      for j in range(i,i*2):
         print(j%2,end=" ")
      print("\n")
pattern(5)

# 1 

# 0 1 

# 1 0 1 

# 0 1 0 1 

# 1 0 1 0 1