# Realizar un programa que compruebe si una cadena contiene una subcadena. Las dos
# cadenas se introducen por teclado.

cadena = input("Escriu una cadena: ")
subcadena = input("Escriu una subcadena per buscar si apareix en la cadena: ")

find = cadena.find(subcadena)

if find == -1:
    print("La subcadena NO es troba dins de la cadena.")
else:
    print("La subcadena SÍ es troba dins de la cadena.")

