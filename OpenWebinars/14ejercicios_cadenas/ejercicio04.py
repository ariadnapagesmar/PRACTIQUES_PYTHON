# Suponiendo que hemos introducido una cadena por teclado que representa una frase
# (palabras separadas por espacios), realiza un programa que cuente cuántas palabras tiene.

cadena = input("Escriu una cadena que representi una frase: ")
llista_paraules = cadena.split()

count = len(llista_paraules)
print(f"La cadena té {count} paraules.")

