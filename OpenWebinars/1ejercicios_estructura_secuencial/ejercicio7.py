# Realiza un programa que reciba una cantidad de minutos y muestre por pantalla a
# cuántas horas y minutos corresponde.

minuts = int(input("Escriu quants minuts vols passar a hores: "))

hores = int(minuts / 60)
resta = minuts % 60

print(f"{minuts} minuts són {hores} hores i {resta} minuts.")