# Algoritmo que pida números hasta que se introduzca un cero. Debe imprimir la suma y
# la media de todos los números introducidos.

numero = -1
suma = 0
comptador = 0

while numero != 0:
    if numero != 0:
        numero = int(input("Escriu un número. Per parar escriu 0: "))
        suma += numero
        comptador += 1

mitjana = suma / comptador

print(f"Suma total = {suma}\n"
      f"Mitjana = {mitjana}")

