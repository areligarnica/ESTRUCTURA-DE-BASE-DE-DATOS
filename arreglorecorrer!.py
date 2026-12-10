#recorrer
Programacion=[]
for i in range (5):
    leng=input("Ingresa un lenguaje de programacion:")
    Programacion.append(leng)
    for i in range(len(Programacion)):
     print("la posicion es:",i)
     print("El lenguaje es",Programacion[i])

#Ordenar
numeros1=[8,4,8,2,9,1,2]     
print(numeros1)
numeros1.sort()
print(numeros1)
