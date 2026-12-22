# Realizar un algoritmo que muestre la tabla de multiplicar de un número
# introducido por teclado.

numero = int(input("Escriu el número que vols multiplicar: "))

for i in range(1, 11):
    multiplicacio = numero * i
    print(f"{numero} x {i} = {multiplicacio}")


