# Escribe un programa en Python que pida un número por teclado y que cree un
# diccionario cuyas claves sean desde el número 1 hasta el número indicado, y los
# valores sean los cuadrados de las claves.
import math

quantitat = int(input("Fins a quin número? "))
diccionari = {}

for i in range(1, quantitat + 1):
    diccionari[i] = math.sqrt(i)

for num in diccionari:
    print(f"{num} -> {diccionari[num]:.2f}")