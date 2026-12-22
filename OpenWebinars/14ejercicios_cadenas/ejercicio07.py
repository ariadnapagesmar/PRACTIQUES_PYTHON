# Pide una cadena y dos caracteres por teclado (valida que sea un carácter) y
# sustituye la aparición del primer carácter en la cadena por el segundo carácter.

cadena = input("Escriu una cadena: ")
caracter1 = input("Escriu el caràcter que vols sustituir: ")

while len(caracter1) != 1:
    print("El que has escrit NO és vàlid.\n")
    caracter1 = input("Escriu el caràcter que vols substituir: ")

caracter2 = input("Escriu el caràcter substitut: ")

while len(caracter2) != 1:
    print("El que has escrit NO és vàlid.\n")
    caracter2 = input("Escriu el caràcter que vols substituir: ")

cadena_nova = cadena.replace(caracter1, caracter2)

print(cadena_nova)