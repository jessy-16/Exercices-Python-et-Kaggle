# Exercice 03 : Une semaine de températures

temperatures = [12.5, 14, 9.5, 17, 21, 19.5, 11]

# Moyenne arrondie à 2 décimales
moyenne = sum(temperatures) / len(temperatures)
print(f"Moyenne : {moyenne:.2f}")
print(f"Min : {min(temperatures)} / Max : {max(temperatures)}")

nb_jours_chauds = 0
for temp in temperatures:
    if temp > 15:
        nb_jours_chauds += 1
print(f"Jours > 15 °C : {nb_jours_chauds}")


fahrenheit = [c * 9 / 5 + 32 for c in temperatures]
print(f"Fahrenheit : {fahrenheit}")


for i, temp in enumerate(temperatures):
    print(f"Jour {i + 1} : {temp} °C")
