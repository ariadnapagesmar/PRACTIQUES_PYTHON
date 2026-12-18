# Una compañía de transporte internacional tiene servicio en algunos países de América
# del Norte, América Central, América del Sur, Europa y Asia. El costo por el servicio
# de transporte se basa en el peso del paquete (máximo 5 kg) y la zona a la que
# va dirigido:

# Zona 1 (América del Norte): 24,00 € / gramo
# Zona 2 (América Central): 20,00 € / gramo
# Zona 3 (América del Sur): 21,00 € / gramo
# Zona 4 (Europa): 10,00 € / gramo
# Zona 5 (Asia): 18,00 € / gramo

pes = int(input("Quants grams pesa el paquet? "))
preu = 0
if 0 < pes <= 5000:
    print("1 - Amèrica del Nord\n"
          "2 - Amèrica central\n"
          "3 - Amèrica del Sud\n"
          "4 - Europa\n"
          "5 - Asia")
    pais = int(input("A quin país vols enviar el paquet (1-5)? "))
    if pais == 1:
        preu = pes * 24
    elif pais == 2:
        preu = pes * 20
    elif pais == 3:
        preu = pes * 21
    elif pais == 4:
        preu = pes * 10
    elif pais == 5:
        preu = pes * 18
    else:
        print("Aquesta ubicació no és vàlida")
else:
    print("Aquest pes no és vàlid")

if preu != 0:
    print(f"El preu total del transport és de {preu} euros")
