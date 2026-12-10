numeros=[int(x)for x in input("Ingresa los numeros separados por espacio:").split()]

buscar=int(input("Ingresa el numero a buscar:"))
encontrado = False

for i in range(len(numeros)):
    if numeros[i] == buscar:
        print("Numeros encontrado en la posicion:",i)
        encontrado== True
        break
    if encontrado == False:
        print("Numero no encontrado")



