ARELI GARNICA

#crear una cola
cola=[]
capacidad=int(input("Ingresa la capacidad:"))
for i in range(capacidad):
    nombre=input("Ingresa un nombre:")
    cola.append(nombre)
print(cola)

#desencolar
att=cola.pop(0)
print(att)
print(cola)

#aver quien es el siguiente en salir

if len (cola)>0:
    siguiente =cola[0]
    cola.pop(0)
    print("El siguiente es:",siguiente)
    print(cola)
    #print("Personas restantes en el cola:",len (cola))

    #print("//////////////////////////////////////2")cola ,cola1 ,cola 2 nombres,numeros ,animalesmediante un menu
#crear una cola para eliminar
    #cola1=["Luis","Pedro","Miguel","Predito","Luisito"]
    
    #while cola1:
        #eliminar =cola1.pop(0)
       # print("El valor es:",eliminar)
#print("la cola esta vacia")







