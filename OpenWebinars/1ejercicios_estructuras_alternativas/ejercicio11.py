# Programa que lea 3 datos de entrada A, B y C, que corresponden a las dimensiones de
# los lados de un triángulo. El programa debe determinar qué tipo de triángulo es,
# teniendo en cuenta:

# Si se cumple Pitágoras entonces es triángulo rectángulo.
# Si solo dos lados del triángulo son iguales entonces es isósceles.
# Si los 3 lados son iguales entonces es equilátero.
# Si no se cumple ninguna de las condiciones anteriores, es escaleno.

costatA = float(input("Escriu la mida del costat A en cm: "))
costatB = float(input("Escriu la mida del costat B en cm: "))
costatC = float(input("Escriu la mida del costat C en cm: "))

if ((costatA **2 + costatB **2 == costatC **2) or (costatA **2 + costatC **2 == costatB **2) or
    (costatB **2 + costatC **2 == costatA **2)):
    print("Triangle rectangle.")
elif costatA == costatB == costatC:
    print("Triangle equilàter.")
elif (costatA == costatB) or (costatA == costatC) or (costatB == costatC):
    print("Triangle isòsceles.")
else:
    print("Triangle escalè.")

