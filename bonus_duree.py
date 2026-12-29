duree_sec= int(input("Entrez la durée du trajet : "))
heure =  duree_sec // 3600
duree_res= duree_sec % 3600 
min=duree_res * 60 // 3600
sec=duree_res % 60
print ( " le trajet est de ", heure , " h", min , "min", sec , "sec" )
