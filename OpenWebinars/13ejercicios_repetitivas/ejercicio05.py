# Algoritmo que pida caracteres e imprima 'VOCAL' si son vocales y 'NO VOCAL' en
# caso contrario. El programa termina cuando se introduce un espacio.

caracter = ""

while caracter != " ":
    caracter = input("Escriu un caràcter. Quan vulguis parar escriu un espai: ").lower()
    if caracter != " ":
        if caracter == "a" or caracter == "e" or caracter == "i" or caracter == "o" or caracter == "u":
            print("El caràcter SÍ és una VOCAL")
        else:
            print("El caràcter NO és una VOCAL")