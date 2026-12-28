
Durée=int(input("Durée en secondes : "))
Duree_heure=Durée//3600
reste=Durée%3600
Duree_minute=reste//60
Duree_secondes=reste%60
print(f"{Duree_heure} h {Duree_minute:02d} min {Duree_secondes:02d} s")