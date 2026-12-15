# La asociación de vinicultores tiene como política fijar un precio inicial al kilo
# de uva, la cual se clasifica en tipos A y B, y además en tamaños 1 y 2. Cuando se
# realiza la venta del producto, esta es de un solo tipo y tamaño. Se requiere
# determinar cuánto recibirá un productor por la uva que entrega en un embarque,
# considerando lo siguiente: si es de tipo A, se le cargan 20 céntimos al precio
# inicial cuando es de tamaño 1; y 30 céntimos si es de tamaño 2. Si es de tipo B,
# se rebajan 30 céntimos cuando es de tamaño 1, y 50 céntimos cuando es de tamaño 2.
# Realice un algoritmo para determinar la ganancia obtenida.

preu_inicial = float(input("Escriu el preu inicial del raïm per kilo, en cèntims: "))
kilos = int(input("Escriu quants kilograms has venut: "))
tipus = input("Escull el tipus de raïm (A o B): ").upper()


if tipus != "A" and tipus != "B":
    print("Aquest tipus no és vàlid.")
else:
    mida = input("Esculla la mida (1 o 2): ")
