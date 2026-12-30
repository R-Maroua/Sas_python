a=int(input("Premier Nombre : "))
b=int(input("Dexieme Nombre : "))
c=int(input("Troisieme Nombre : " ))
if ( a==0 or b == 0 or c== 0 ):
    print("Produit nul" )
elif (a>0 and b>0 and c>0 ) or ( a<0 and b<0 and c>0 ) or ( a<0 and b>0 and c<0) :
    print("Produit positif ")
elif ( a< 0 and b<0 and c<0 ) or ( a<0 and b >0  and c >0 ) or ( a> 0 and b<0 and c>0) or ( a >0 and b>0 and c<0 ) :
    print("Produit négatif")