# El director de una escuela está organizando un viaje de estudios y requiere
# determinar cuánto debe cobrar a cada alumno y cuánto debe pagar a la compañía de
# viajes por el servicio. La forma de cobrar es la siguiente: si son 100 alumnos o más,
# el costo por cada alumno es de 65 euros; de 50 a 99 alumnos, el costo es de 70 euros;
# de 30 a 49, de 95 euros; y si son menos de 30, el costo de la renta del autobús es
# de 4000 euros, sin importar el número de alumnos. Realice un algoritmo que permita
# determinar el pago a la compañía de autobuses y lo que debe pagar cada alumno por
# el viaje.


nens = int(input("Quants nens vindran al viatge? "))

if nens >= 100:
    preu_viatge = nens * 65
    print(f"Cada alumne haurà de pagar 65 euros, i el preu del viatge serà de {preu_viatge} euros.")
elif 50 <= nens <= 99:
    preu_viatge = nens * 70
    print(f"Cada alumne haurà de pagar 70 euros, i el preu del viatge serà de {preu_viatge} euros.")
elif 30 <= nens <= 49:
    preu_viatge = nens * 95
    print(f"Cada alumne haurà de pagar 95 euros, i el preu del viatge serà de {preu_viatge} euros.")
else:
    preu_nens = 4000 / nens
    print(f"Cada alumne haurà de pagar {preu_nens} euros, i el preu del viatge serà de 4000 euros.")
