# Codifica un programa en Python que nos permita guardar los nombres de los alumnos
# de una clase y las notas que han obtenido. Cada alumno puede tener distinta cantidad
# de notas. Guarda la información en un diccionario cuyas claves serán los nombres de
# los alumnos y los valores serán listas con las notas de cada alumno.

# El programa pedirá el número de alumnos que vamos a introducir, pedirá su nombre e
# irá pidiendo sus notas hasta que introduzcamos un número negativo. Al final el programa
# nos mostrará la lista de alumnos y la nota media obtenida por cada uno de ellos.

# Nota: si se introduce el nombre de un alumno que ya existe, el programa nos
# dará un error.

quantitat = int(input("Quants alumnes vols guardar? "))
diccionari = {}

while quantitat != len(diccionari):
    nom = input("Escriu el nom de l'alumne: ").title().strip()
    if nom in diccionari:
        print("ERROR: aquest alumne ja està afegit.")
    else:
        diccionari[nom] = []
        nota = 1
        while nota > 0:
            nota = int(input("Escriu les notes de l'alumne. Escriu un número negatiu quan hagis acabat: "))
            if nota > 0:
                diccionari[nom].append(nota)

for alumne, notes in diccionari.items():
    suma = 0
    comptador = 0
    for nota in notes:
        suma += nota
        comptador += 1
    mitjana = suma / comptador
    print(f"{alumne}: {mitjana}")

print(diccionari)











