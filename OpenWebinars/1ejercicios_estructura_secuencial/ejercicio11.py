# Pide al usuario dos números y muestra la "distancia" entre ellos (el valor absoluto
# de su diferencia, de modo que el resultado sea siempre positivo).

num1 = int(input("Escriu un número: "))
num2 = int(input("Escriu un altre número: "))

comptador = 0

if num1 < num2:
    while num1 < num2:
        comptador += 1
        num1 += 1
else:
    while num2 < num1:
        comptador += 1
        num2 += 1


print(f"La diferència entre els dos números és: {comptador}")