# Realizar un algoritmo que pida números (se pedirá por teclado la cantidad de
# números a introducir). El programa debe informar de cuántos números introducidos
# son mayores que 0, menores que 0 e iguales a 0.

quantitat = int(input("Quants números introduiràs? "))
comptador = 0
comptador_positius = 0
comptador_negatius = 0
comptador_zeros = 0

while comptador != quantitat:
    numero = int(input("Escriu un número: "))
    if numero > 0:
        comptador_positius += 1
    elif numero < 0:
        comptador_negatius += 1
    elif numero == 0:
        comptador_zeros += 1
    comptador += 1

print(f"Comptador positius: {comptador_positius}"
      f"\nComptador negatius: {comptador_negatius}"
      f"\nComptador zeros: {comptador_zeros}")
