# Introducir una cadena de caracteres e indicar si es un palíndromo. Una palabra
# palíndroma es aquella que se lee igual adelante que atrás.

cadena = input("Escriu una cadena de caràcters: ")
cadena_reves = cadena[::-1]

if cadena == cadena_reves:
    print("La cadena SÍ és palíndroma")
else:
    print("La cadena NO és palíndroma")

