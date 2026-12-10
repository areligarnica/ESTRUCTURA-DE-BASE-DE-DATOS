
ARELI GARNICA
#metodo burbuja -bubble sort
def burbujasort(): 
  #metodo burbuja -bubble sort
    for i in range (len(numeros)):
        for j  in range(len(numeros)-1):
            if numeros[j] > numeros[ j+1]:
                aux=numeros[j]
                numeros[j]=numeros [j+ 1]
                numeros[j+ 1] =aux
            print("lista ordenada",numeros)

def seleccionsort():
#metodo de seleccion -seleccion sort

    for i in range(len(numeros)):
        menor= i 
        for j in range (i + 1, len(numeros)):
           if numeros[j] < numeros[menor]:
            menor=j
        aux=numeros[i]               
        numeros[i]=numeros[menor]    
        numeros[menor] =aux
    print("lista ordenada:",numeros)                      

def inserccionsort():
#metodo de inserccion -insertion sort          
    
    for i in range (1,len(numeros)):
        actual= numeros[i]
        j = i - 1

        while j >= 0 and numeros[j] > actual:
           numeros[j + 1] = numeros[j]                    
           j-=1
        numeros[j + 1] = actual
    print("lista ordenada:",numeros)


#metodo de mezcla -merge sort
def merge_sort(lista):

    if len(lista) >1:
        mitad=len(lista)//2
        izquierda=lista[:mitad]
        derecha=lista[mitad:]
        merge_sort(izquierda)
        merge_sort(derecha)
        i=j=k=0
        while i < len (izquierda)and j< len(derecha):
            if izquierda[i] < derecha[j]:
                lista[k]=izquierda[i]
                i+=1
            else:
                lista[k] =derecha[j]
                j+=1
            k +=1
        while i< len (izquierda):
            lista[k]=izquierda[i]
            i += 1
            k +=1
        while j <len(derecha):
            lista[k]=derecha[j]
            j+=1
            k+=1


#ordenamiento rapido   
def quicksort(lista,inicio,fin):

    if inicio<fin :
        pivote=lista[fin]
        i=inicio - 1

        for j in range (inicio,fin):
            if lista[j]<= pivote:
                i +=1
                lista[i],lista[j]=lista[j],lista[i]
        lista[i+1],lista[fin]=lista[fin],lista[i+1]
        p=i+1

        quicksort(lista,inicio,p-1)
        quicksort(lista,p +1,fin)


while True:
        print("Menu principal:")
        print("1.-metodo burbuja")
        print("2.-metodo seleccion")
        print("3.-metodo de interseccion")
        print("4.-metodo de mergesort")
        print("5.-metodo de Quicksort")
        print("6.-Salir")

        opcion = input("Elige una opcion: ")
        
        n=input("Ingresa los numeros separados por espacio:")
        numeros=[int(x)for x in n.split()]

        if opcion == "1":  
            print("Lista ordenada:", burbujasort())

        elif opcion == "2":
            print("Lista ordenada:", seleccionsort())

        elif opcion == "3":
            print("Lista ordenada:", inserccionsort())
            
        elif opcion == "4":
            print("Lista ordenada:", merge_sort(numeros))

        elif opcion == "5":
            quicksort(numeros, 0, len(numeros) - 1)
            print("Lista ordenada:", numeros)

        elif opcion=="6":
            print("has salido")
            break
        else:
            print("Opcion invalida")






