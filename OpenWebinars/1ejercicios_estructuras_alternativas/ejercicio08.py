# Algoritmo que pida dos números nota y edad y un carácter sexo y muestre el mensaje
# 'ACEPTADA' si la nota es mayor o igual a cinco, la edad es mayor o igual a
# dieciocho y el sexo es 'F'. En caso de que se cumpla lo mismo, pero el sexo sea 'M',
# debe imprimir 'POSIBLE'. Si no se cumplen dichas condiciones se debe mostrar
# 'NO ACEPTADA'.

nota = int(input("Escriu la teva nota: "))
edat = int(input("Escriu la teva edat: "))
sexe = input("Escriu M si ets sexe masculí, o F si ets sexe femení: ").upper()

if nota >= 5 and edat >= 18:
    if sexe == "F":
        print("ACCEPTADA")
    elif sexe == "M":
        print("POSIBLE")
else:
    print("NO ACCEPTADA")