# Escribe un programa que pida el límite inferior y superior de un intervalo. Si el
# límite inferior es mayor que el superior, lo tiene que volver a pedir. A
# continuación se van introduciendo números hasta que introduzcamos el 0. Cuando
# termine el programa dará las siguientes informaciones:

# La suma de los números que están dentro del intervalo (intervalo abierto).
# Cuántos números están fuera del intervalo.
# Informa si hemos introducido algún número igual a los límites del intervalo.

limit_inferior = int(input("Escriu el límit inferior de l'interval: "))
limit_superior = int(input("Escriu el límit superior de l'interval: "))

while limit_inferior > limit_superior:
    print("El límit inferior no pot ser més gran que el superior.\n")
    limit_superior = int(input("Escriu el límit superior de l'interval: "))

numero = None
suma = 0
comptador = 0
igual_limit = False

while numero != 0:
    numero = int(input("Escriu un número. Quan vulguis parar escriu 0: "))
    if numero != 0:
        if limit_inferior < numero < limit_superior:
            suma += numero
        elif numero < limit_inferior or numero > limit_superior:
            comptador += 1
        elif numero == limit_inferior or numero == limit_superior:
            igual_limit = True

print(f"Suma total números dins dels límits: {suma}\n"
      f"Comptador números fora del límit: {comptador}\n"
      f"Has introduït un número exactament igual als límits? {igual_limit}")