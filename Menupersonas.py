ARELI GARNICA
Nombre=[]
edad=[]

def insertar_Nombre():
    nuevonombre=input ("ingresa un nombre:")
    Nombre.append(nuevonombre)
    print("El nombre se ha agregado correctamente.")
    
def insertar_edad():
    nuevoedad=int(input ("ingresa una edad:"))
    edad.append(nuevoedad)
    print("La edad se ha agregado correctamente:")

def modificar_Nombre():
    posicion =int(input("ingresa la posicion que quieres modificar:"))
    nuevo=input("ingresa el nuevo nombre:")
    Nombre[posicion]=nuevo
    print("Tu arreglo modificado .", Nombre)

def modificar_edad():
    posicion =int (input("ingresa la posicion que quieres modificar:"))
    nuevo=int(input("ingresa la nueva edad:"))
    edad[posicion]=nuevo

    print("Tu arreglo modificado .",edad)
    

def buscar_Nombre():
    buscar = input("Ingresa el nombre que buscas: ")

    if buscar in Nombre:
        
        print("El nombre se encuentra en la posición:",Nombre.index(buscar))
        
    else:
        print("El nombre no existe")

def buscar_edad():
    buscar= int(input("Ingresa la edad que buscas: "))

    if buscar in edad:
        print("se encuentra en la posición:",  edad.index(buscar))
    else:
        print("La edad no se encuentra en la lista.") 

def recorrer_Nombre():
    for i in range(len(Nombre)):
        print("La posición es:",Nombre[i])


def recorrer_edad():
    for i in range(len(edad)):
        print(i,"-",Nombre[i])
        

def ordenar_Nombre():
    Nombre.sort()
    print("Nombres ordenados:", Nombre)


def ordenar_edad():
    edad.sort()
    print("Edades ordenadas :", edad)


def eliminar_Nombre():
    posicion = int(input("Ingresa la posición que quieres eliminar: "))

    Nombre.pop(posicion)
    print("Nombre eliminado correctamente.")

   
def eliminar_edad():
    posicion = int(input("Ingresa la posición que quieres eliminar: "))
    edad.pop(posicion)
    print("Edad eliminada correctamente.")
    


def mostrar_Nombre():
    print("La lista de estudiantes es:", Nombre)


def mostrar_edad():
    print("La lista de edades es:", edad)
    

while True:
    print ("Menu")
    print ("1.-Insertar")
    print ("2.-Modificar ")
    print ("3.-Buscar")
    print ("4.-Recorrer")
    print ("5.-Ordenar")
    print ("6.-Eliminar")
    print ("7.-Mostrar")
    print ("8.-Salir")

    opcion = input("Ingresa una opción: ")

    if opcion == "1":
        insertar_Nombre()
        insertar_edad()

    elif opcion == "2":
        modificar_Nombre()
        modificar_edad()

    elif opcion == "3":
        buscar_Nombre()
        buscar_edad()

    elif opcion == "4":
        recorrer_Nombre()
        recorrer_edad()

    elif opcion == "5":
        ordenar_Nombre()
        ordenar_edad()

    elif opcion == "6":
        eliminar_Nombre()
        eliminar_edad()

    elif opcion == "7":
        mostrar_Nombre()
        mostrar_edad()

    elif opcion == "8":
        print("ha finalizado.")
        break

    else:
        print("Opción inválida.")
