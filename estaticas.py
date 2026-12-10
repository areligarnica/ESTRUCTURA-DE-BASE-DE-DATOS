capacidad_maxima =int(input("ingresa la capacidad:"))
pila=[]
#elementos
#isempy
def isEpty():
    return len (pila ) == 0

def isFull():
    return len(pila)== capacidad_maxima

def push(elemento):
    if isFull():
        print("no se pueden agregar elementos")
    else:
        pila.append(elemento)
        print("se agrego correctamente el elemento")

def pop():
    if isEpty():
        print("No se puede eliminar nada")
        return None
    else:
        elemento_eli=pila.pop()
        print("Se ha eliminado correctamente",elemento_eli)
        return elemento_eli
    
def peek():
    if isEpty():
        print("La pila esta vacia,no hay un elemento en la cima:")
        return None
    else:
        return pila[-1]
print("¿la pila esta vacia",isEpty())
for i in range (capacidad_maxima):
    agregar=int (input("Agrega un valor:"))
    push(agregar)
    print (pila)
