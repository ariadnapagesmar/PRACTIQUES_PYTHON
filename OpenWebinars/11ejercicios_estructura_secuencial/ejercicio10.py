# Un alumno desea saber cuál será su calificación final en la materia de
# Algoritmos. Dicha calificación se compone de los siguientes porcentajes:
#        55% del promedio de sus tres calificaciones parciales.
#        30% de la calificación del examen final.
#        15% de la calificación de un trabajo final.

parcial1 = float(input("Escriu la nota del primer examen parcial: "))
parcial2 = float(input("Escriu la nota del segon parcial: "))
parcial3 = float(input("Escriu la nota del tercer: "))

promedio_parcial = ((parcial1 + parcial2 + parcial3) / 3) * 0.55

examen_final = float(input("Escriu la nota del examen final: "))

examen_porciento = examen_final * 0.3

trabajo_final = float(input("Escriu la nota del projecte final: "))

trabajo_porciento = trabajo_final * 0.15

nota_final = promedio_parcial + examen_porciento + trabajo_porciento
print(f"La qualificació final és: {nota_final}")