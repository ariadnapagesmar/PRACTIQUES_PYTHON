# Diseñar un algoritmo que nos diga el dinero que tenemos (en euros y céntimos) después
# de pedirnos cuántas monedas tenemos de 2 €, 1 €, 50 céntimos, 20 céntimos o 10 céntimos.

euros2 = int(input("Monedes de 2 euros: "))
euros1 = int(input("Monedes d'1 euro: "))
centims50 = int(input("Monedes de 50 céntims: "))
centims20 = int(input("Monedes de 20 céntims: "))
centims10 = int(input("Monedes de 10 céntims: "))

total_centims = (centims50 * 50) + (centims20 * 20) + (centims10 * 10)
total_euros = (euros2 * 2) + euros1 + (total_centims / 100)
print(total_euros)