# Una empresa tiene el registro de las horas que trabaja diariamente un empleado
# durante la semana (seis días) y requiere determinar el total de éstas, así como el
# sueldo que recibirá por las horas trabajadas.

sou = float(input("Escriu el teu sou per hora: "))
total_hores = 0
for dia in range(1, 7):
    hores = int(input(f"Quantes hores has fet el dia {dia}? "))
    total_hores += hores

total_sou = sou * total_hores
print(f"Has fet en total {total_hores} hores aquesta setmana.\n"
      f"Has cobrat un total de {total_sou:.2f} euros aquesta setmana.")

