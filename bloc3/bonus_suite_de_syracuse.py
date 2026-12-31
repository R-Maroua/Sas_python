n =int(input(" n = "))
i=0
max = n 
while n>1 : 
   i=i+1
   if n%2 == 0 :
      n = n//2
   else : 
      n=  3*n +1 
   if n > max:
    max = n    
print(f"{i} étapes , maximum {max}")     