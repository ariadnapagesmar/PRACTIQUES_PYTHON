# Un ciclista parte de una ciudad A a las HH horas, MM minutos y SS segundos. El
# tiempo de viaje hasta llegar a otra ciudad B es de T segundos. Escribir un
# algoritmo que determine la hora de llegada a la ciudad B.

ciutat_hores = int(input("A quina hora surt el ciclista: "))
ciutat_minuts = int(input("A quins minuts surt el ciclista: "))
ciutat_segons = int(input("A quins segons surt el ciclista: "))

desti_total_segons = int(input("A quants segons està la ciutat: "))

sortida_segons = (ciutat_hores * 3600 + ciutat_minuts * 60 + ciutat_segons) + desti_total_segons

desti_hores = sortida_segons // 3600
desti_minuts = (sortida_segons % 3600) // 60
desi_segons = ((sortida_segons % 3600) % 60)

print(f"Arribarà a les {desti_hores}:{desti_minuts}:{desi_segons}")