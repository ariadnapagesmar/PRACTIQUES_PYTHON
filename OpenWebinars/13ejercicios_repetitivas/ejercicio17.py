# Una empresa les paga a sus empleados con base en las horas trabajadas en la semana.
# Para esto, se registran los días que trabajó y las horas de cada día. Realice un
# algoritmo para determinar el sueldo semanal de N trabajadores y además calcule
# cuánto pagó la empresa por los N empleados.

sou = float(input("Quant cobren per hora? "))
empleats = int(input("Quants empleats són? "))
hores_total = 0

for empleat in range(1, empleats + 1):
    dies = int(input(f"Quants dies ha treballat l'empleat {empleat} aquesta setmana? "))
    hores_setmanals = 0
    for dia in range(1, dies + 1):
        hores = int(input(f"Quantes hores ha treballat l'empleat {empleat} el dia {dia}? "))
        hores_setmanals += hores
    hores_total += hores_setmanals
    sou_setmanal = hores_setmanals * sou
    print(f"L'empleat {empleat} ha de cobrar {sou_setmanal:.2f} euros aquesta setmana.")

pagament_total = hores_total * sou
print(f"L'empresa va pagar {pagament_total:.2f} euros en total.")
