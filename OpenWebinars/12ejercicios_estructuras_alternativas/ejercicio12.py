# Escribir un programa que lea un año e indique si es bisiesto. Nota: un año es
# bisiesto si es un número divisible por 4, pero no si es divisible por 100,
# excepto que también sea divisible por 400.

any = int(input("Escriu un any: "))

if any % 4 == 0:
    if any % 100 == 0 and any % 400 != 0:
        print("NO és any de traspàs.")

    elif any % 100 == 0 and any % 400 == 0:
        print("SÍ és any de traspàs.")

    elif any % 100 != 0:
        print("SÍ és any de traspàs.")

else:
    print("NO és anys de traspàs.")