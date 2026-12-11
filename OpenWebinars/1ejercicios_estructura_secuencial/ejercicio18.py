# Pedir el nombre y los dos apellidos de una persona y mostrar las iniciales.

nom = input("Escriu el teu nom: ")
cognom1 = input("Escriu el teu primer cognom: ")
cognom2 = input("Escriu el segon cognom: ")

sigla_nom = nom[:1].upper()
sigla_cognom1 = cognom1[:1].upper()
sigla_cognom2 = cognom2[:1].upper()

print(f"Les sigles del teu nom són: {sigla_nom}{sigla_cognom1}{sigla_cognom2}")