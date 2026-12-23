# Realizar un ejemplo de menú, donde podemos escoger las distintas opciones hasta
# que seleccionamos la opción de "Salir".


resposta = None

while resposta != "0":
    resposta = input("Menú: \n"
          "1 - Opció 1\n"
          "2 - Opció 2\n"
          "3 - Opció 3\n"
          "4 - Opció 4\n"
          "0 - Sortir\n"
          "Escull una opció: ")
    if resposta == "1":
        print("Ets dins de l'opció 1")
    elif resposta == "2":
        print("Ets dins de l'opció 2")
    elif resposta == "3":
        print("Ets dins de l'opció 3")
    elif resposta == "4":
        print("Ets dins de l'opció 4")
    else:
        print("Aquesta opció no és vàlida")

print("Adéu!")

