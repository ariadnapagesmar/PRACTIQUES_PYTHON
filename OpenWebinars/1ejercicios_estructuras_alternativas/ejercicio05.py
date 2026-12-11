# Escribe un programa que pida un nombre de usuario y una contraseña y si se ha
# introducido "pepe" y "asdasd" se indica "Has entrado al sistema", si no se da un error.

usuari = input("Escriu el teu usuari: ")
contrasenya = input("Escriu la teva contrasenya: ")

if usuari == "pepe" and contrasenya == "asdasd":
    print("Has entrat al sistema.")
else:
    print("La contrasenya o l'usuari són incorrectes.")