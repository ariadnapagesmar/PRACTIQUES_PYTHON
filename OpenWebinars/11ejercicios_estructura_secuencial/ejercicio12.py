# Pide al usuario dos pares de números x1,y1 y x2,y2, que representen dos puntos en
# el plano. Calcula y muestra la distancia entre ellos.
# Fórmula -> d = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
import math

x1 = int(input("Escriu la x del primer punt: "))
y1 = int(input("Escriu la y del primer punt: "))

x2 = int(input("Escriu la x del segon punt: "))
y2 = int(input("Escriu la y del segon punt: "))

distancia = float(math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2))

print(f"La distància entre els dos punts és de {distancia} centímetres.")