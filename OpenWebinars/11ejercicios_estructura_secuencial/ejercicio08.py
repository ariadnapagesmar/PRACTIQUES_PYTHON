# Un vendedor recibe un sueldo base más un 10% extra por comisión de sus ventas. El
# vendedor desea saber cuánto dinero obtendrá por concepto de comisiones por las tres
# ventas que realiza en el mes y el total que recibirá en el mes tomando en cuenta su
# sueldo base y comisiones.

sou_base = float(input("Escriu el sou base: "))
venta1 = float(input("Escriu el preu de la venta 1: "))
venta2 = float(input("Escriu el preu de la venta 2: "))
venta3 = float(input("Escriu el preu de la venta 3: "))

comissio = venta1 * 0.1 + venta2 * 0.1 + venta3 * 0.1
sou_total = sou_base + comissio

print(f"El vendedor rebrà {comissio} euros en comissions, i en total cobrarà {sou_total} euros.")

