Article=input("Article : ")
Prix=float(input("Prix : "))
Quantité=int(input("Quantité : "))
remise=int(input("Remise en % : "))
print("3 * Cahier")
total = Prix * Quantité
print(f"Total : {total} DH")
Remise = total * remise / 100
print(f"Remise : {Remise} DH")
payer = total - Remise
print(f" À payer : {payer} DH")



