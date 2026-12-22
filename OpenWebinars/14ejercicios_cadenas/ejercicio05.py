# Si tenemos una cadena con un nombre y apellidos, realizar un programa que muestre
# las iniciales en mayúsculas.

nom_complet = input("Escriu el teu nom i cognoms: ")
nom_split = nom_complet.split()

for nom in nom_split:
    print(nom[0].upper())


