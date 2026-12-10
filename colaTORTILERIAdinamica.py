class ColaTortilleriaDinamica:
    def __init__(self):
        self.cola = [] 

    def enqueue(self,cliente):
        self.cola.append(cliente)
        print("el cliente se ha agregado correctamente")


    def front(self):
        if len(self.cola)==0:
            print("la cola esta vacia")

        else:
            print("el primer cliente es:",self.cola[0])

    def rear(self):
        if len(self.cola)== 0:
            print("la cola esta vacia")
        
        else:
            print("el ultimo cliente es:",self.cola[-1])


    def dequeue(self):
        if len(self.cola)==0:
            print("la cola esta vacia")
            return None
        eliminado= self.cola.pop(0)
        return eliminado       


    def mostrar(self):
        if len (self.cola) ==0:
            print("La cola esta vacia")
        else:
            print("clientes en espera",self.cola)   

mi_cola = ColaTortilleriaDinamica()


while True:

    print("Menu COLA DINAMICA")
    print("1.-Agregar cliente")
    print("2.-Ver primer cliente")
    print("3.-Ver ultimo cliente")
    print("4.-Atender cliente")
    print("5.-Mostrar fila")
    print("6.-Salir")

    opcion = input("SELECCIONA UNA OPCION: ")

    if opcion == "1":
        cliente=input(" Ingresa el nombre del cliente :")
        mi_cola.enqueue(cliente)
       

    elif opcion == "2":
        mi_cola.front()

    elif opcion == "3":
        mi_cola.rear()

    elif opcion == "4":
        eliminado = mi_cola.dequeue()
        print("Elemento eliminado:", eliminado)

    elif opcion == "5":
        mi_cola.mostrar()

    elif opcion == "6":
        print("Has salido")
        break

    else:
        print("Opcion invalida")  



