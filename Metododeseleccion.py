ARELI GARNICA
#metodo de seleccion -seleccion sort
numeros=[int(x)for x in  input("Ingresa los numeros separados con espacio:").split()]
for i in range(len(numeros)):
    menor= i 
    for j in range (i + 1,len(numeros)):
        if numeros[j] < numeros[menor]:
            menor=j

    aux= numeros[1]
    numeros[i]=numeros[menor]
    numeros[menor]=aux


print("lista ordenada:",numeros)


#metodo de inserccion -insertion sort          
#i indice que tiene el ciclo    ,se inserta en el lugar que va
numeros=[int(x)for x in  input("Ingresa los numeros separados con espacio:").split()]
for i in range (1,len(numeros)):
    actual= numeros[i]
    j = i - 1

    while j >=0 and numeros[j ]> actual:
        numeros[j +1 ]=numeros [j]
        j-= 1
    numeros[j + 1  ] = actual 
print("lista ordenada:",numeros)  






