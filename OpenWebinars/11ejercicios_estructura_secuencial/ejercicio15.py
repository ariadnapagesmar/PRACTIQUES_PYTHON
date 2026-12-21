# Dadas dos variables numéricas A y B, que el usuario debe teclear, se pide realizar
# un algoritmo que intercambie los valores de ambas variables y muestre cuánto valen al
# final las dos variables.

num_a = int(input("Número A: "))
num_b = int(input("Número B: "))

num_aux = num_a
num_a = num_b
num_b = num_aux

print(f"El número A ara val: {num_a}\n"
      f"El número B ara val: {num_b}")

