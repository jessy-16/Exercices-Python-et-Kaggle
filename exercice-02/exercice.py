# Exercice 02 : Classer avec des conditions

temperature = -3

if temperature < 0:
    categorie = "gel"
elif temperature < 15:
    categorie = "froid"
elif temperature < 25:
    categorie = "doux"
else:
    categorie = "chaud"

print(f"{temperature} °C : {categorie}")


for temperature in [-3, 0, 15, 31]:
    if temperature < 0:
        categorie = "gel"
    elif temperature < 15:
        categorie = "froid"
    elif temperature < 25:
        categorie = "doux"
    else:
        categorie = "chaud"
    print(f"{temperature} °C : {categorie}")

print()

# Année bissextile 
# Tester avec 2024, 1900 et 2000
for annee in [2024, 1900, 2000]:
    if (annee % 4 == 0 and annee % 100 != 0) or annee % 400 == 0:
        print(f"{annee} : bissextile")
    else:
        print(f"{annee} : non bissextile")
