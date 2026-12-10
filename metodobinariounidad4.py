
numeros=[int(x)for x in input("Ingresa los numeros separados por espacio:")]

buscar=int(input("Ingresa el numeros a buscar:"))
inicio=0
fin = len (numeros) -1
encontrado = False

while inicio<= fin:
    medio = (inicio + fin) // 2

    if numeros[medio] == buscar:
        print("Numero encontrado en la posicion:",medio)
        encontrado = True
        break
    elif buscar < numeros[medio]:
        fin = medio -1
    else:
        inicio= medio + 1
if encontrado == False:
    print("Numero no encontrado")


