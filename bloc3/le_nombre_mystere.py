i=0
while True : 
    n = int(input("Ton nombre : "))
    i=i+1
    if n==37 : 
        print(f"Bravo , trouvé en {i} essais") 
        break 
    elif n > 37 :
        print("trop grand")
    elif  n < 37 :
        print("trop petit") 

    
