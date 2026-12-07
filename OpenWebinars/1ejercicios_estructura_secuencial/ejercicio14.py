# Dado un número de dos cifras, diseñe un algoritmo que permita obtener el número
# invertido.

num = int(input("Escriu un número de dues xifres: "))

num1 = num // 10
num2 = num % 10

num_invertit = int(f"{num2}{num1}")

print(f"{num} -> {num_invertit}")
