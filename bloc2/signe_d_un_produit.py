n1 =int(input("Premier nombre : "))
n2= int(input("Dexieme nombre : "))
if (n1 > 0 and n2 > 0 ) or ( n1 <0 and n2 <0 ) :
    print(" Produit Positif")
elif n1 < 0 or n2 < 0 :
    print( " Produit négatif")
else : 
    print(" Produit nul")
