# Realizar un algoritmo para determinar cuánto ahorrará una persona en un año, si
# al final de cada mes deposita cantidades variables de dinero; además, se quiere
# saber cuánto lleva ahorrado cada mes.

estalvi_total = 0

for mes in range(1, 13):
    estalvi_mensual = float(input(f"Quant has estalviat el mes número {mes}? "))
    estalvi_total += estalvi_mensual
    print(f"El mes {mes} has estalviat {estalvi_mensual} euros. "
          f"El estalvi total fins ara és {estalvi_total} euros")

print(f"Estalvi total: {estalvi_total:.2f} euros")