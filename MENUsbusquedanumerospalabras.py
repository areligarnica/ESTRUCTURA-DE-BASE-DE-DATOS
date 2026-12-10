ARELI GARNICA

import math
def secuencial_numeros():
    buscar=int(input("Ingresa el numero a buscar:"))
    encontrado=False

    for i in range(len(numeros)):
        if numeros[i]== buscar:
            print("Numeros encontrado en la posicion:",i)
            encontrado =True
            break
        if encontrado== False:
            print("Numero no encontrado")

def binario_numeros():
    buscar=int(input("Ingresa el numero a buscar:"))

    inicio=0 
    fin =len (numeros)-1
    encontrado=False

    while inicio<=fin:
        medio=(inicio + fin)//2

        if numeros[medio]==buscar:
            print("Numero encontrado en la posicion: ",medio)
            encontrado=True
            break
        elif buscar< numeros [medio]:
            fin = medio -1
        else:
            inicio =medio + 1
        if encontrado == False:
            print("Numero no encontrado")

def interpolacion_numeros():
    buscar=int (input("Ingresa un numero a buscar:"))

    inicio=0
    fin=len(numeros)-1
    while(inicio<=fin
          and buscar>= numeros[inicio]
          and buscar<=numeros[fin]
    ):
        pos= inicio+ (
        (buscar-numeros[inicio]) *
        (fin-inicio)
        // (numeros[fin]-numeros[inicio]))

        if numeros[pos] == buscar:
            print("numeros encontrado en la posicion:",pos)
            break
        elif numeros[pos] <buscar:
            inicio=pos + 1
        else:
            fin = pos - 1
    else:
        print("numero no encontrado")


def busquedadesaltos_numeros():
    buscar=int(input("Ingresa el numero a buscar:"))
    n=len (numeros)
    salto=int(math.sqrt(n))

    inicio= 0
    fin=salto 

    while inicio< n and numeros[min(fin,n)-1]< buscar:

        inicio=fin
        fin +=salto
        if inicio>= n:
            print("Numero no ensontrado")
            return
    for i in range(inicio,min(fin,n)):
        if numeros[i]==buscar:
            print("Numero encontrado en  la posicion",i)
            return
      
    print("Numero no encontrado")

def exponencial_numeros():
    buscar=int(input("Ingresar el numero buscar:"))

    n=len(numeros)
    indice=-1

    if n> 0 and numeros[0]== buscar:
        indice= 0
    else:

        i=1 
        while i< n and numeros[i]<= buscar:

            i=i *2

        inicio=i//2
        fin=min(i,n-1)

        while inicio <= fin :

            medio = (inicio + fin ) //2

            if numeros[medio]== buscar:
                indice=medio
                break

            elif numeros[medio]< buscar:
                inicio = medio + 1

            else:
                fin=medio - 1

    if indice != -1:

        print("numero encontrado en el indice:", indice)

    else:

        print("Numero no encontrado")   


def secuencial_palabras():
    buscar=input("Ingresa la palabra a buscar:")

    for i in range(len(palabras)):
        if palabras[i]== buscar:
            print("palabra encontrada en la posicion:",i)
            return
        
    print("Palabra no encontrada")


def binario_palabras():
    buscar = input("Ingresa la palabra a buscar: ")

    inicio = 0
    fin = len(palabras) - 1

    while inicio <= fin:
        medio = (inicio + fin) // 2

        if palabras[medio] == buscar:
            print("Palabra encontrada en la posición:", medio)
            return

        elif buscar < palabras[medio]:
            fin = medio - 1

        else:
            inicio = medio + 1

    print("Palabra no encontrada")

def interpolacion_palabras():
    buscar=input("Ingresar la palabra a buscar:")
    inicio=0
    fin=len(palabras)-1
    while inicio<=fin and buscar>=palabras[inicio]and buscar<=palabras[fin]:
        var_inicio=ord(palabras [inicio][0])
        var_fin=ord(palabras[fin][0])
        var_buscar=ord(buscar[0])

        if var_fin == var_inicio:
            pos= inicio
        else:
            pos=inicio+((var_buscar-var_inicio)*(fin-inicio)//(var_fin-var_inicio))
        
        if palabras[pos]<buscar:
            print("palabra encontrada en la posicion:",pos)
        elif palabras[pos]<buscar:
            inicio=pos + 1
        else:
            fin =pos-1
    else:
        print("palabras no encontrada")


def busquedadesalto_palabras():
    buscar = input("Ingresa la palabra a buscar: ")

    n = len(palabras)
    salto = int(math.sqrt(n))

    inicio = 0
    fin = salto

    while inicio < n and palabras[min(fin, n)-1] < buscar:
        inicio = fin
        fin += salto

        if inicio >= n:
            print("Palabra no encontrada")
            return

    for i in range(inicio, min(fin, n)):
        if palabras[i] == buscar:
            print("Palabra encontrada en la posición:", i)
            return

    print("Palabra no encontrada")


def exponencial_palabras():
    buscar = input("Ingresa la palabra a buscar: ")

    n = len(palabras)

    if n > 0 and palabras[0] == buscar:
        print("Palabra encontrada en la posición: 0")
        return

    i = 1

    while i < n and palabras[i] <= buscar:
        i *= 2

    inicio = i // 2
    fin = min(i, n - 1)

    while inicio <= fin:
        medio = (inicio + fin) // 2

        if palabras[medio] == buscar:
            print("Palabra encontrada en la posición:", medio)
            return

        elif palabras[medio] < buscar:
            inicio = medio + 1

        else:
            fin = medio - 1

    print("Palabra no encontrada")


while True:
    print("MENU PRINCIPAL")
    print("1.-Numeros")
    print("2.-Palabras")
    print("3.-SALIR")

    opcion=input("ELIGE UNA OPCION:")
    if opcion=="1":
        n=input("Ingresa los numeros separados por espacios:")
        numeros=[int(x) for x in n.split()]
        numeros.sort()

        print("METODOS de Busqueda")
        print("1.-metodo secuencial")
        print("2.-metodo binario")
        print("3.-metodo de interpolacion")
        print("4.-metodo busqueda de saltos ")
        print("5.-busqueda exponencial   ")
        print("6.-Salir")

        opcion=input("Elige una opcion:")  
        if opcion=="1":        
            secuencial_numeros()
    
        elif opcion == "2":
            binario_numeros()
    
        elif opcion == "3":
            interpolacion_numeros()
                
        elif opcion == "4":
            busquedadesaltos_numeros() 
    
        elif opcion =="5":
            exponencial_numeros() 
    
        elif opcion =="6":
            print("Has salido")
        else:
            print("Opcion invalida")

    elif opcion=="2":
        palabras=input("Ingresa las palabras separadas con espacio").split()
        palabras.sort()
        print("METODOS de Busqueda")
        print("1.-metodo secuencial")
        print("2.-metodo binario")
        print("3.-metodo de interpolacion")
        print("4.-metodo de busqueda de saltos")
        print("5.-metodo de busqueda exponencial")
        print("6.-SALIR")

        opcion=input("Elige una opcion:")
        if opcion =="1":
            secuencial_palabras()

        elif opcion =="2":
            binario_palabras()

        elif opcion =="3":
            interpolacion_palabras()

        elif opcion =="4":
            busquedadesalto_palabras()

        elif opcion =="5":
            exponencial_palabras() 

        elif opcion=="6":
            print("Has salido")
        else:
            print("Opcion invalida")

    elif opcion=="3":
        print("Programa Finalizado")
        break
    else:
        print("OPCION INVALIDA")


