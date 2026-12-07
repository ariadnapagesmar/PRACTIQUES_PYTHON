# Un ciclista parte de una ciudad A a las HH horas, MM minutos y SS segundos. El
# tiempo de viaje hasta llegar a otra ciudad B es de T segundos. Escribir un
# algoritmo que determine la hora de llegada a la ciudad B.

ciutat_hores = int(input("A quina hora surt el ciclista: "))
ciutat_minuts = int(input("A quins minuts surt el ciclista: "))
ciutat_segons = int(input("A quins segons surt el ciclista: "))

desti_segons = int(input("A quants segons està la ciutat: "))

sortida_segons = ciutat_hores * 3600 + ciutat_minuts * 60 + ciutat_segons * 60
