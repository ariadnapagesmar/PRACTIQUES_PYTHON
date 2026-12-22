# Escribe un programa que dados dos números, uno real (base) y un entero positivo
# (exponente), saque por pantalla el resultado de la potencia. No se puede utilizar
# el operador de potencia.

base = int(input("Escriu el número base: "))
exponent = int(input("Escriu el número exponent: "))
resultat = 1

for i in range(1, exponent + 1):
    resultat *= base

print(resultat)