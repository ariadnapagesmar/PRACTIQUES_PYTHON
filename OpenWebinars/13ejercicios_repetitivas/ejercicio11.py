# Escribe un programa que diga si un número introducido por teclado es o no
# primo. Un número primo es aquel que sólo es divisible entre él mismo y la unidad.

# Nota: Es suficiente probar hasta la raíz cuadrada del número para ver si es divisible
# por algún otro número.

import math

numero = int(input("Escriu un número: "))
es_primari = None

for i in range(2, math.isqrt(numero) + 1):
    if numero % i == 0:
        es_primari = False
    else:
        es_primari = True


if es_primari:
    print(f"El {numero} SÍ és un número primari")
else:
    print(f"El {numero} NO és un número primari")