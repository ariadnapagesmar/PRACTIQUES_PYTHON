# Realiza un programa que pida por teclado el resultado (dato entero) obtenido al
# lanzar un dado de seis caras y muestre por pantalla el número en letras
# (dato cadena) de la cara opuesta al resultado obtenido:

# Nota 1: En las caras opuestas de un dado de seis caras están los
# números: 1-6, 2-5 y 3-4.

# Nota 2: Si el número del dado introducido es menor que 1 o mayor que 6, se mostrará
# el mensaje: "ERROR: número incorrecto.".


num = int(input("Quin número mostra el dau? "))

while num < 1 or num > 6:
    print("ERROR: número invàlid.")
    num = int(input("Quin número mostra el dau? "))

num_oposat = ""
if num == 1:
    num_oposat = "sis"
elif num == 2:
    num_oposat = "cinc"
elif num == 3:
    num_oposat = "quatre"
elif num == 4:
    num_oposat = "tres"
elif num == 5:
    num_oposat = "dos"
elif num == 6:
    num_oposat = "un"

print(f"El costat oposat del dau és: {num_oposat}")