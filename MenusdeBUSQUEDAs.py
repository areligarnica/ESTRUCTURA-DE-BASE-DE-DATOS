ARELI GARNICA

#metodo secuencial(lineal)
def secuencial():  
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

print("/////////////////////")
#metodo binario
def binario():
    numeros=[int(x)for x in input("Ingresa los numeros separados por espacio:").split]

    buscar=int(input("Ingresa el numero a buscar:"))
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
            inicio = medio + 1
        if encontrado == False:
            print("Numero no encontrado")


print("//////////////")

def interpolacion():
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

print("///////////////////////")

#busqueda de saltos

def busquedadesaltos():
    import math           
    numeros=[1,3,5,7,9,15,20,30,40,5]
    buscar=int(input("Ingresa el numero a buscar:"))

    n=len(numeros)
    salto=int(math.sqrt(n))  


    inicio= 0
    fin = salto     #se divide en bloques y se toma el menor

    while inicio < n and numeros [min(fin,n)-1] < buscar:

        inicio=fin
        fin += salto  

        if inicio >= n:
            break
        for i in range(inicio, min(fin,n)):
            if numeros [i]==buscar:
                print("Numero encontrado en la posicion:",i)
                break
        else:
            print("Numero no encontrado")

print("///////////////////")


#busqueda exponencial

def busquedaexponencial():
numeros=[2,4,6,8,2,10,12,14,65,68]
buscar=int(input("Ingresa el numero buscar:"))


n=len(numeros)
indice =-1

if n> 0 and numeros[0]== buscar:
    indice= 0

else:#cada 2 numeros
    i = 1
    while i < n and numeros[i] <= buscar :
        i=i * 2

    inicio= i //2
    fin= min(i,n-1)

    while inicio <= fin :
        medio = (inicio + fin ) //2
        if numeros[medio]== buscar:
            indice=medio
            break
        elif numeros[medio]< buscar:
            inicio = medio + 1
        else:
            fin=medio - 1

if medio != -1:

    print("numero encontrado en el indice:", indice)

else:

    print("Numero no encontrado")





while True:
        print("Menu principal:")
        print("1.-metodo secuencial(lineal)")
        print("2.-metodo binario")
        print("3.-metodo de interpolacion")
        print("4.-metodo busqueda de saltos ")
        print("5.-busqueda exponencial   ")
        print("6.-Salir")







        opcion = input("Elige una opcion: ")
        
        n=input("Ingresa los numeros separados por espacio:")
        numeros=[int(x)for x in n.split()]

        if opcion == "1":  
            print("Lista ordenada:", secuencial())

        elif opcion == "2":
            print("Lista ordenada:", binario())

        elif opcion == "3":
            print("Lista ordenada:", interpolacion())
            
        elif opcion == "4":
            print("Lista ordenada:", busquedadesaltos() )

        elif opcion =="5":
            print("Lista ordenada:", busquedaexponencial() )

        elif opcion =="6":
            print("Has salido")
            break
        else:
            print("Opcion invalida")
