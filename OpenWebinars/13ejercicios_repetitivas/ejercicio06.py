# Escribir un programa que imprima todos los números pares entre dos números que se
# le pidan al usuario.

num1 = int(input("Escriu el primer número: "))
num2 = int(input("Escriu el segon número: "))

for i in range(num1 + 1, num2):
    if i % 2 == 0:
        print(i)


