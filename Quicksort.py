#ordenamiento rapido   pivote numeros de la derecha siempre van  a ser mayores
def quicksort(lista,inicio,fin):
    if inicio<fin :
        pivote=lista[fin]
        i=inicio - 1

        for j in range (inicio,fin):
            if lista[j]<= pivote:
                i +=1
                lista[i],lista[j]=lista[j],lista[i]
        lista[i+1],lista[fin],lista[fin],lista[i+1]
        p=i+1

        quicksort(lista,inicio,p-1)
        quicksort(lista,p +1,fin)

numeros=[int(x)for x in  input("Ingresa los numeros separados con espacio:").split()]
for i in range (1,len(numeros)):
    actual= numeros[i]
    j = i - 1
    
quicksort(numeros,0,len(numeros)-1)
print("la lista ordenada:",numeros)
