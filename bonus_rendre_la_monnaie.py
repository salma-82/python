m=int(input("Monnaie à rendre : "))
Billets_50= m//50
reste=m%50
Billets_20=reste //20
reste=reste % 20
Pièces_10=reste //10
reste=reste % 10
Pièces_5=reste //5
reste=reste % 5
Pièces_2=reste//2
reste=reste % 2
Pièces_1=reste//1
print(f"Billets de 50 : {Billets_50}")
print(f"Billets de 20 : {Billets_20}")
print(f"Pièces de 10 : {Pièces_10}")
print(f"Pièces de 5 : {Pièces_5}")
print(f"Pièces de 2 : {Pièces_2}")
print(f"Pièces de 1 : {Pièces_1}")
