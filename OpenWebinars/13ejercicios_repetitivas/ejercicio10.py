# Algoritmo que muestre la tabla de multiplicar de los números 1, 2, 3, 4 y 5.

comptador = 1

while comptador != 6:
    for i in range(1, 11):
        print(f"{comptador} x {i} = {comptador * i}")
    print("")
    comptador += 1