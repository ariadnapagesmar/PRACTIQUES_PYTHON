# Escribe un programa que lea una cadena y devuelva un diccionario con la cantidad
# de apariciones de cada carácter en la cadena.

cadena = input("Escriu una cadena de caràcters: ")
diccionari = {}

for caracter in cadena:
    if caracter in diccionari:
        diccionari[caracter] += 1
    else:
        diccionari[caracter] = 1


print(diccionari)




