volume = float(input("Volume en m^3 : "))
if volume < 0 :
    print("erreur")

if volume <= 6 : 
    prix = 2 * volume
elif volume > 6 and volume <=20 :
    prix = 2 * 6 + 5 * ( volume - 6 )
else : prix = 2 * 6 + 5 * 14 + 8* (volume - 20)
print(f"A payer : {prix:.2f} DH")