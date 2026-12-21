# Crea un programa que pida al usuario dos números y muestre su división si el segundo
# no es cero, o un mensaje de aviso en caso contrario.

num1 = int(input("Escriu el número que vols dividir: "))
num2 = int(input("Escriu entre quant vols dividir-ho: "))

if num2 == 0:
    print("NO pot dividir entre ZERO, crack.")
else:
    divisio = num1 / num2
    print(f"{num1} / {num2} = {divisio}")