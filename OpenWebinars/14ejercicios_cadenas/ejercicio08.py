# Realizar un programa que lea una cadena por teclado y convierta las mayúsculas a
# minúsculas y viceversa.

cadena = input("Escriu una cadena en majúscules i minúscules: ")
cadena_nova = ""

for lletra in cadena:
    if lletra.isupper():
        cadena_nova += lletra.lower()
    elif lletra.islower():
        cadena_nova += lletra.upper()

print(cadena_nova)




