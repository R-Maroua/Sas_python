article =input ( " Article : ")
prix = float(input(" Prix : "))
quantite = int(input("Quantité : "))
remise = float(input(" Remise : "))
print (quantite , "X" , article)
total = quantite * prix 
print(f"Total : {total:.2f} ")
remise = total * remise / 100 
print(f"Remise : {remise:.2f} ")
a_payer = total - remise
print (f"A payer : {a_payer:.2f}")