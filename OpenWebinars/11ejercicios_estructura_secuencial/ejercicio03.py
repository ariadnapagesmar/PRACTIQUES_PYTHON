# Dados los catetos de un triángulo rectángulo, calcular su hipotenusa.

import math

a = float(input("Escriu el costat A del triàngle rectàngle en cm: "))
b = float(input("Escriu el costat B del triàngle rectàngle en cm: "))

hipotenusa = math.sqrt((a * a) + (b * b))

print(f"La hipotenusa del triàngle és: {hipotenusa} cm")