# La política de cobro de una compañía telefónica es: cuando se realiza una
# llamada, el cobro es por el tiempo que esta dura, de tal forma que los primeros
# cinco minutos cuestan 1 euro, los siguientes tres, 80 céntimos, los siguientes
# dos minutos, 70 céntimos, y a partir del décimo minuto, 50 céntimos. Además, se
# carga un impuesto de 3 % cuando es domingo, y si es otro día, en turno de mañana,
# 15 %, y en turno de tarde, 10 %. Realice un algoritmo para determinar cuánto debe
# pagar por cada concepto una persona que realiza una llamada.

temps = int(input("Quants minuts has estat en trucada? "))
dia = input("Quin dia de la setmana has fet la trucada? ").lower()
hora = int(input("Has fet la trucada pel dematí (1) o per la tarda (2)?" ))

preu_base = 0

if temps <= 5:
    preu_base = temps * 1
elif 5 < temps <= 8:
    primera_part = 5 * 1
    preu_base = (temps - 5) * 0.8 + primera_part
elif 8 < temps <= 10:
    primera_part = 5 * 1
    segona_part = 3 * 0.8
    preu_base = (temps - 8) * 0.7 + primera_part + segona_part
elif temps > 10:
    primera_part = 5 * 1
    segona_part = 3 * 0.8
    tercera_part = 2 * 0.7
    preu_base = (temps - 10) * 0.5 + primera_part + segona_part + tercera_part

impost = 0

if dia == "diumenge":
    impost = preu_base * 0.03
elif hora == 1:
    impost = preu_base * 0.15
elif hora == 2:
    impost = preu_base * 0.1

preu_final = preu_base + impost
print(f"El preu final de la trucada és de {preu_final:.2f} euros.")

