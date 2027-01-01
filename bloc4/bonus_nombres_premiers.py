
def est_premier(n):
    c=0
    for i in range (1 , n+1):
        if n%i == 0 :     
         c=c+1 
    if c == 2 : 
     return True
    else :
       return False


def compter_premier(limite):
   c=0
   for i in range (1 , limite):
    if est_premier(i)==True:
      c=c+1
   return c
print(est_premier(91))
print(compter_premier(100))        