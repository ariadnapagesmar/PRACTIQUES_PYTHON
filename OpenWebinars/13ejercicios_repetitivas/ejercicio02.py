# Crea una aplicación que permita adivinar un número. La aplicación genera un número
# aleatorio del 1 al 100. A continuación va pidiendo números y va respondiendo
# si el número a adivinar es mayor o menor que el introducido, además de los intentos
# que te quedan (tienes 10 intentos para acertarlo). El programa termina cuando se
# acierta el número (además te dice en cuántos intentos lo has acertado). Si se
# llega al límite de intentos, te muestra el número que había generado.
from random import randint

numero_secret = randint(1, 100)
comptador = 0

numero_usuari = 0

while comptador < 10 and numero_secret != numero_usuari:
    numero_usuari = int(input("Adivina el número del 1 al 100: "))
    if numero_usuari < numero_secret:
        print("El número secret és més GRAN")
    elif numero_usuari > numero_secret:
        print("El número secret és més PETIT")

    comptador = comptador + 1

if numero_usuari == numero_secret:
    print(f"FELICITATS, HAS ENDEVINAT EL NÚMERO SECRET EN {comptador} INTENTS")
else:
    print(f"T'has quedat sense intents :( el número secret era {numero_secret}")







