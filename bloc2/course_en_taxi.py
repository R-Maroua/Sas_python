
prix_C = float(input("Prix : "))
heure = int(input("Heure : "))
if heure < 0 or heure > 23  or prix_C <0 : 
    print("erreur ")

if heure < 6 or heure >= 20 :
    a_payer = prix_C * 1.5
    print (f" Prix A payer : {a_payer:.2f} DH ")   
else:
    a_payer = prix_C
    print (f" Prix A payer : {a_payer:.2f} DH ")       