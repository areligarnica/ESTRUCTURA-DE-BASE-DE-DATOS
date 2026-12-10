#busqueda exponencial

numeros=[1,3,5,6,78,90]
buscar=(input("Ingresa el numero buscar:"))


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
