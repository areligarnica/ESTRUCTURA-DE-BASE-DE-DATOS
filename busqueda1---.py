#busqueda de saltos
import math           #
numeros=[1,3,5,7,9,15,20,30,40,56]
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
        print("Numero encontrado",i)
        break
else:
    print("Numero no encontrado")
