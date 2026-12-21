# Escribir un algoritmo para calcular la nota final de un estudiante, considerando que:
# por cada respuesta correcta 5 puntos, por una incorrecta -1 y por respuestas en
# blanco 0. Imprime el resultado obtenido por el estudiante.

correctes = int(input("Quantes respostes has encertat: "))
incorrectes = int(input("Quantes respostes has fallat: "))

puntuacio = (correctes * 5) - incorrectes
print(f"{correctes}\n"
      f"{incorrectes}")
print(f"La teva nota és: {puntuacio}")