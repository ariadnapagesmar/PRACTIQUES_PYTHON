# Mostrar en pantalla los N primeros números primos. Se pide por teclado la cantidad
# de números primos que queremos mostrar.
import math

num = 3
numeros_primaris = []
quantitat = int(input("Quants números primaris vols buscar? "))

while len(numeros_primaris) < quantitat:
    es_primo = True
    for i in range(2, math.isqrt(num) + 1):
        if num % i == 0:
            es_primo = False
    if es_primo:
        numeros_primaris.append(num)
    num += 1

print(numeros_primaris)

