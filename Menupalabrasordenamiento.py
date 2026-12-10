ARELI GARNICA

def burbujasort(): 
  #metodo burbuja 
    for i in range (len(palabras)):
        for j  in range(len(palabras)-1):
            if palabras[j] > palabras[ j+1]:
                aux=palabras[j]
                palabras[j]=palabras [j+ 1]
                palabras[j+ 1] =aux
    print("lista ordenada:",palabras)  
    

def seleccionsort():

    for i in range(len(palabras)):
        menor= i 
        for j in range (i + 1, len(palabras)):
           if palabras[j] < palabras[menor]:
            menor=j
        aux=palabras[i]               
        palabras[i]=palabras[menor]    
        palabras[menor] =aux
    print("lista ordenada:",palabras)                      

def inserccionsort():
#metodo de inserccion         
    
    for i in range (1,len(palabras)):
        actual= palabras[i]
        j = i - 1

        while j >= 0 and palabras[j] > actual:
           palabras[j + 1] = palabras[j]                    
           j-=1
        palabras[j + 1] = actual
    print("lista ordenada:",palabras)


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
 while True:
    n = input("Ingresa las palabras separadas por espacio: ")
    palabras = [x for x in n.split()]

    print("Menu principal:")
    print("1.- metodo burbuja")
    print("2.- metodo seleccion")
    print("3.- metodo inserccion")
    print("4.- metodo merge sort")
    print("5.- metodo quicksort")
    print("6.- Salir")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        burbujasort()
        break

    elif opcion == "2":
        seleccionsort()
        break
    elif opcion == "3":
        inserccionsort()
        break
    elif opcion == "4":
        merge_sort(palabras)
        print("Lista ordenada:", palabras)
        break
    elif opcion == "5":
        quicksort(palabras, 0, len(palabras) - 1)
        print("Lista ordenada:", palabras)
        break
    elif opcion == "6":
        print("Has salido")
        break

    else:
        print("Opcion invalida")


