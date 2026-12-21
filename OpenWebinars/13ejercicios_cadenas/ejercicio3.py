# Pide una cadena y un carácter por teclado (valida que sea un carácter) y
# muestra cuántas veces aparece el carácter en la cadena.

cadena = input("Escriu una cadena: ")
caracter = input("Escriu un caràcter: ")

while len(caracter) != 1:
    print("ERROR: has d'escriure UN CARÀCTER.")
    caracter = input("Escriu un caràcter: ")

count = cadena.count(caracter)
print(f"Surt -> {count} cops")