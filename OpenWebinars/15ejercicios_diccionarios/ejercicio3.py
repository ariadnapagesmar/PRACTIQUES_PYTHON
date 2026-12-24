# Vamos a crear un programa en Python donde vamos a declarar un diccionario para
# guardar los precios de las distintas frutas. El programa pedirá el nombre de la
# fruta y la cantidad que se ha vendido y nos mostrará el precio final de la fruta
# a partir de los datos guardados en el diccionario. Si la fruta no existe nos
# dará un error. Tras cada consulta el programa nos preguntará si queremos hacer
# otra consulta.

diccionari = {"poma": 1.99, "taronja": 2.22, "mandarina": 1.25, "melo": 4.5, "cirera": 1.05, "maduixa": 2.78}
fruita = None

while fruita != "sortir":
    fruita = input("Quina fruita vols comprar? Escriu 'sortir' quan hagis acabat: ").lower().strip()

    if fruita in diccionari:
        kg = float(input("Quants kilograms vols comprar? "))
        preu = diccionari[fruita] * kg
        print(f"{kg} kilograms de {fruita} són: {preu} euros")
    else:
        print("Aquesta fruita no la tenim, ho sentim molt. Escolleix un altre.")

