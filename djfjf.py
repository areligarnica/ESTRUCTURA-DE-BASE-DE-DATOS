Nombre = [] 
edad = []


def insertar_Nombre():
    nuevonombre = input("Ingresa un nombre: ")
    Nombre.append(nuevonombre)
    print("El nombre se ha agregado correctamente.")

def insertar_edad():
    nuevoedad = int(input("Ingresa una edad: "))
    edad.append(nuevoedad)
    print("La edad se ha agregado correctamente.")
    print("Tu lista final es:", Nombre, edad)

def modificar_Nombre():
    posicion = int(input("Ingresa la posición del nombre que quieres modificar: "))
    if 0 <= posicion < len(Nombre):
        nuevo = input("Ingresa el nuevo nombre: ")
        Nombre[posicion] = nuevo
        print("Nombre modificado correctamente.")
    else:
        print("Posición inválida.")

    print("Nombres:", Nombre)


def modificar_edad():
    posicion = int(input("Ingresa la posición de la edad que quieres modificar: "))

    if 0 <= posicion < len(edad):
        nuevo = int(input("Ingresa la nueva edad: "))
        edad[posicion] = nuevo
        print("Edad modificada correctamente.")
    else:
        print("Posición inválida.")

    print("Edades:", edad)
    print("Lista final:", Nombre, edad)


def buscar_Nombre():
    buscarNombre = input("Ingresa el nombre que buscas: ")

    if buscarNombre in Nombre:
        posicion = Nombre.index(buscarNombre)
        print("El nombre se encuentra en la posición:", posicion)
    else:
        print("El nombre no se encuentra en la lista.")


def buscar_edad():
    buscaredad = int(input("Ingresa la edad que buscas: "))

    if buscaredad in edad:
        posicion = edad.index(buscaredad)
        print("La edad se encuentra en la posición:", posicion)
    else:
        print("La edad no se encuentra en la lista.")


def recorrer_Nombre():
    for i in range(len(Nombre)):
        print("La posición es:", i)
        print("El estudiante es:", Nombre[i])


def recorrer_edad():
    for i in range(len(edad)):
        print("La posición es:", i)
        print("La edad es:", edad[i])


def ordenar_Nombre():
    Nombre.sort()
    print("Nombres ordenados:", Nombre)


def ordenar_edad():
    edad.sort()
    print("Edades ordenadas:", edad)


def eliminar_Nombre():
    posicion = int(input("Ingresa la posición que quieres eliminar: "))

    if 0 <= posicion < len(Nombre):
        Nombre.pop(posicion)
        print("Nombre eliminado correctamente.")
    else:
        print("Posición inválida.")


def eliminar_edad():
    posicion = int(input("Ingresa la posición que quieres eliminar: "))

    if 0 <= posicion < len(edad):
        edad.pop(posicion)
        print("Edad eliminada correctamente.")
    else:
        print("Posición inválida.")

    print("Lista final:", Nombre, edad)

def mostrar_Nombre():
    print("Lista de nombres:", Nombre)

def mostrar_edad():
    print("Lista de edades:", edad)




while True:
  
    print("1.- Insertar")
    print("2.- Modificar")
    print("3.- Buscar")
    print("4.- Recorrer")
    print("5.- Ordenar")
    print("6.- Eliminar")
    print("7.- Mostrar")
    print("8.- Salir")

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
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida.")