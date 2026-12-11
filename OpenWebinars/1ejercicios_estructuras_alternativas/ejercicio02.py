# Algoritmo que pida un número y diga si es positivo, negativo o 0.

num = int(input("Escriu un número: "))

if num > 0:
    print("El número és positiu.")
elif num < 0:
    print("El número és negatiu.")
else:
    print("El número és zero.")