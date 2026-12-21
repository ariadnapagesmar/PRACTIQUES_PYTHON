# Escribe un programa que pida una fecha (día, mes y año) y diga si es correcta.

dia = int(input("Escriu el dia: "))
mes = int(input("Escriu el mes: "))
any = int(input("Escriu l'any: "))

correcte = f"La data és correcta: {dia}/{mes}/{any}"
incorrecte = f"La data no és correcta: {dia}/{mes}/{any}"

if ((mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12)
    and 0 < dia <= 31):
    print(correcte)
elif (mes == 4 or mes == 6 or mes == 9 or mes == 11) and 0 < dia <= 30:
    print(correcte)
elif (mes == 2 and ((any % 4 == 0 and any % 100 != 0) or
     (any % 4 == 0 and any % 100 == 0 and any % 400 == 0)) and 0 < dia <= 29):
    print(correcte)
elif (mes == 2 and (any % 4 != 0 or (any % 4 == 0 and any % 100 == 0 and any % 400 != 0))
      and 0 < dia <= 28):
    print(correcte)
else:
    print(f"La data no és correcta: {dia}/{mes}/{any}")


