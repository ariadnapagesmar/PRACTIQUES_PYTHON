# Una empresa les paga a sus empleados con base en las horas trabajadas en la semana.
# Realice un algoritmo para determinar el sueldo semanal de N trabajadores y, además,
# calcule cuánto pagó la empresa por los N empleados.

sou = float(input("Quant cobren per hora? "))
empleats = int(input("Quants empleats són? "))
pagament_total = 0

for empleat in range(1, empleats + 1):
    hores = int(input(f"Quantes hores ha fet l'empleat {empleat} aquesta setmana? "))
    sou_setmanal = sou * hores
    print(f"L'empleat {empleat} ha cobrat {sou_setmanal:.2f} euros aquesta setmana.")
    pagament_total += sou_setmanal

print(f"L'empresa va pagar {pagament_total:.2f} euros en total.")

