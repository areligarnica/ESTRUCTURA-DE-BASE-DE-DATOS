numeros=[15,8,6,9,3,5,2]

buscar=int(input("Ingresa el numero a buscar:"))
encontrado =False

for i in range(len(numeros)):
    if numeros[i]==buscar:
        print("Numeros encontrado en la posicion:")
        encontrado==True
        break
    if encontrado ==False:
        print("Numero encontrado")


