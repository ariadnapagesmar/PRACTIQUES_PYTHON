# Calcular el perímetro y área de un rectángulo dada su base y su altura.

amplada = float(input("Escriu l'amplada del rectàngle en cm: "))
alsada = float(input("Escriu l'alçada del rectàngle en cm: "))

perimetre = 2 * (alsada + amplada)
area = amplada * alsada

print(f"El perímetre del rectàngle és: {perimetre} cm\n"
    f"La superfície del rectàngle és: {area} cm2")

