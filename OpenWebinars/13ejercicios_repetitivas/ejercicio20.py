# Mostrar en pantalla los N primeros números primos. Se pide por teclado la cantidad
# de números primos que queremos mostrar.

import math

quantitat = int(input("Quants números primaris vols saber? "))
primaris = []

while len(primaris) != quantitat:
    for i in range(2, math.isqrt(num) + 1):
        if num % i == 0:
            es_primari = False
        else:
            primaris.append(num)

print("Números primaris: ")
for num in primaris:
    print(num)