# Escribir un programa que implemente una agenda. En la agenda se podrán guardar
# nombres y números de teléfono. El programa nos dará el siguiente menú:

# Añadir/modificar: nos pide un nombre. Si el nombre se encuentra en la agenda, debe
# mostrar el teléfono y, opcionalmente, permitir modificarlo si no es correcto. Si el
# nombre no se encuentra, debe permitir ingresar el teléfono correspondiente.
# Buscar: nos pide una cadena de caracteres, y nos muestra todos los contactos cuyos
# nombres comiencen por dicha cadena.
# Borrar: nos pide un nombre y, si existe, nos preguntará si queremos borrarlo de
# la agenda.
# Listar: nos muestra todos los contactos de la agenda.

# Implementar el programa con un diccionario.

agenda = {"Ari": 640812192, "Pere": 654321987}

opcio = 0

while opcio != 5:
    opcio = int(input("Benvingut a la teva agenda de contactes!\n"
              "1 - Afegir/Modificar contacte.\n"
              "2 - Buscar contacte.\n"
              "3 - Esborrar contacte.\n"
              "4 - Llistar agenda.\n"
              "5 - Sortir\n"))
    if opcio == 1:
        nom = input("Escriu el nom del contacte: ").strip().title()
        if nom in agenda:
            print(f"{nom} - {agenda[nom]}")
            modificar = int(input("Escriu 1 un altre cop si vols modificar el número de telèfon"
                                  "o 0 per tornar al menú: "))
            if modificar == 1:
                telefon = int(input("Escriu el nou número de telèfon: "))
                agenda[nom] = telefon








print(agenda)
