# Escribe un programa que pida un número entero entre uno y doce e imprima el número
# de días que tiene el mes correspondiente. Si introducimos otro número nos da un error.


mes = int(input("Escriu un mes en números (1-12): "))

if mes == 1:
    print("Gener - 31 dies")
elif mes == 2:
    print("Febrer - 28/29 dies")
elif mes == 3:
    print("Març - 31 dies")
elif mes == 4:
    print("Abril - 30 dies")
elif mes == 5:
    print("Maig - 31 dies")
elif mes == 6:
    print("Juny - 30 dies")
elif mes == 7:
    print("Juliol - 31 dies")
elif mes == 8:
    print("Agost - 31 dies")
elif mes == 9:
    print("Setembre - 30 dies")
elif mes == 10:
    print("Octubre - 31 dies")
elif mes == 11:
    print("Novembre - 30 dies")
elif mes == 12:
    print("Desembre - 31 dies")
else:
    print("Error: el número no és vàlid")