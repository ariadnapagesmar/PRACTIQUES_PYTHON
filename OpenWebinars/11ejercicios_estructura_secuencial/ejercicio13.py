# Realizar un algoritmo que lea un número y que muestre su raíz cuadrada y su raíz
# cúbica. Python3 no tiene ninguna función predefinida que permita calcular la raíz
# cúbica, ¿cómo se puede calcular?
import math

num = int(input("Escriu un número: "))

arrel_quadrada = math.sqrt(num)
arrel_cubica = math.cbrt(num)

print(f"Arrel quadrada de {num} = {arrel_quadrada}\n"
      f"Arrel cúbica de {num} = {arrel_cubica}")
