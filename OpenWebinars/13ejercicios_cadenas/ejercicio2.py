# Realizar un programa que compruebe si una cadena leída por teclado comienza por
# una subcadena introducida por teclado.

cadena = input("Escriu una cadena de text: ")
subcadena = input("Escriu una subcadena per comprovar si la cadena comença així: ")

if cadena.startswith(subcadena):
    print("SÍ")
else:
    print("NO")