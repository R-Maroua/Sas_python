
def factorielle(n):
    if n ==0 :
        return 1
    fact =n
    for i in range (1 ,n):
        fact = fact * i
    return fact

def est_carre_parfait(nombre):
   x=0
   for i in range ( 0 , nombre // 2):
        if i**2 == nombre:
           x = 1
   if x==1  or nombre ==0: 
     return True
   else : 
     return False
        
print(factorielle(5))
print(factorielle(6))
print(est_carre_parfait(0)) 
print(est_carre_parfait(81)) 
print(est_carre_parfait(15)) 
print(est_carre_parfait(36)) 
print(est_carre_parfait(18)) 
