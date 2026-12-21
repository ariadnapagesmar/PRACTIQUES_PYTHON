# Una tienda ofrece un descuento del 15% sobre el total de la compra y un cliente
# desea saber cuánto deberá pagar finalmente por su compra.

pagament_total = float(input("Escriu el preu total de la compra: "))
descompte = pagament_total * 0.15
pagament_final = pagament_total - descompte

print(f"El pagament final és de {pagament_final} euros.")