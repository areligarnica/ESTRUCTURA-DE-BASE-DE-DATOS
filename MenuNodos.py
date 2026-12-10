ARELI GARNICA
class Nodo:
    def __init__(self,dato):
        self.dato=dato
        self.izquierda =None
        self.derecha=None
        
def preorden(nodo):
    if nodo:
        print(nodo.dato,end= " ")
        preorden(nodo.izquierda)
        preorden(nodo.derecha)  
        
def inorden(nodo):
    if nodo:
        inorden(nodo.izquierda)
        print(nodo.dato,end= " ")
        inorden(nodo.derecha)
        
def postorden(nodo):
    if nodo:
        postorden(nodo.izquierda)
        postorden(nodo.derecha)
        print(nodo.dato, end= " ")
        
        
n1 = int(input("Ingrese el nodo 1: "))
n2 = int(input("Ingrese el nodo 2: "))
n3 = int(input("Ingrese el nodo 3: "))
n4 = int(input("Ingrese el nodo 4: "))
n5 = int(input("Ingrese el nodo 5: "))
n6 = int(input("Ingrese el nodo 6: "))
n7 = int(input("Ingrese el nodo 7: "))
n8 = int(input("Ingrese el nodo 8: "))
n9 = int(input("Ingrese el nodo 9: "))
n10 = int(input("Ingrese el nodo 10: "))

raiz = Nodo(n1)
raiz.izquierda = Nodo(n2)
raiz.derecha = Nodo(n3)
raiz.izquierda.izquierda = Nodo(n4)
raiz.izquierda.derecha = Nodo(n5)
raiz.derecha.izquierda = Nodo(n6)
raiz.derecha.derecha = Nodo(n7)
raiz.izquierda.izquierda.izquierda = Nodo(n8)
raiz.izquierda.izquierda.derecha = Nodo(n9)
raiz.derecha.derecha.izquierda = Nodo(n10)      
           
while True:
    print("menu Arbol")
    print("1.- preorden")
    print("2.- inorden")
    print("3.- postorden")
    print("4.- Salir")


    opcion = input("Elige una opción: ")

    if opcion == "1":
        print("el recorrido preorden es:")
        preorden(raiz)
        
    if opcion =="2":
    
        print("el recorrido inorden es:")
        inorden(raiz)
        
    if opcion =="3":
        print("el postorden es:")
        postorden(raiz)
        
    if opcion =="4":
        print("Has salido")
        break
    












        



