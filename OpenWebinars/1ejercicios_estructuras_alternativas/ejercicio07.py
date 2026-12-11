# Realiza un algoritmo que calcule la potencia, para ello pide por teclado la base y
# el exponente. Pueden ocurrir tres cosas:

# El exponente sea positivo, solo tienes que imprimir la potencia.
# El exponente sea 0, el resultado es 1.
# El exponente sea negativo, el resultado es 1/potencia con el exponente positivo.

base = int(input("Escriu la base de la potència: "))
exponent = int(input("Escriu l'exponent de la potència: "))

if exponent > 0:
    print(f"{base} elevat a {exponent} és igual a {base ** exponent}")
else:
    if exponent == 0:
        print(f"{base} elevat a {exponent} és igual a 1")
    else:
        potencia = 1 / (base ** abs(exponent))
        print(f"{base} elevat a {exponent} és igual a {potencia}")