# Realiza un programa que pida el día de la semana (del 1 al 7) y escriba el día
# correspondiente. Si introducimos otro número nos da un error.

dia = int(input("Escriu un dia de la setmana en números (1-7): "))

if dia == 1:
    print("Dilluns")
elif dia == 2:
    print("Dimarts")
elif dia == 3:
    print("Dimecres")
elif dia == 4:
    print("Dijous")
elif dia == 5:
    print("Divendres")
elif dia == 6:
    print("Dissabte")
elif dia == 7:
    print("Diumenge")
else:
    print("Error: el número no és vàlid")