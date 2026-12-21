# Dos vehículos viajan a diferentes velocidades (v1 y v2) y están distanciados por una
# distancia d. El que está detrás viaja a una velocidad mayor. Se pide hacer un
# algoritmo para ingresar la distancia entre los dos vehículos (km) y sus respectivas
# velocidades (km/h) y con esto determinar y mostrar en qué tiempo (minutos) alcanzará
# el vehículo más rápido al otro.

# temps = distància / velocitat

# Exemple amb números

# Distància entre ells: 30 km
# Cotxe de darrere (ràpid): 90 km/h
# Cotxe de davant (lent): 60 km/h

# Velocitat d'apropament: 90 − 60 = 30 km/h
# Temps: 30 km / 30 km/h = 1 hora
# Passat a minuts: 1 × 60 = 60 minuts

# Com ho pots plantejar al programa
# Pensa-ho en tres passos, en paraules:

# Demanar les tres dades: distància i les dues velocitats.
# Calcular el temps en hores amb la idea de la velocitat relativa.
# Passar-ho a minuts i mostrar-lo.

v1 = float(input("Escriu la velocitat del primer vehicle: "))
v2 = float(input("Escriu la velocitat del segon vehicle: "))
distancia = float(input("Escriu la distància entre els dos vehicles: "))

vel_apropament = v2 - v1
temps = distancia / vel_apropament
temps_minuts = temps * 60

print(f"El segon vehicle trigarà {temps_minuts} minuts en arribar fins al primer vehicle.")

