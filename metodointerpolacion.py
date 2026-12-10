numeros3=[int(x)for x in input("Ingresa los numeros separados por espacio:").split()]


buscar2=int(input("Ingresa un numero a buscar:"))

inicio2= 0
fin2= len(numeros3) -1

while inicio2<= fin2 and buscar2 >= numeros3[inicio2] and buscar2<= numeros3[fin2]:

    pos= inicio2+ ((buscar2-numeros3[inicio2]) *
    (fin2-inicio2)// (numeros3[fin2]-numeros3[inicio2]))

    if numeros3[pos]== buscar2:
        print("numeros encontrado en la posicion:",pos)
        break
    elif numeros3[pos] <buscar2:
        inicio2=pos + 1
    else:
        fin2 = pos - 1
else:
    print("numero no encontrado")        