i=1
p=1
h = int(input("Hauteur : "))
while i <= h:
    texte = "*"*p
    print(texte.center(h*5)) 
    p=p+2
    i=i+1