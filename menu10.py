estudiantes = []

def agregar():
    nuevoestudiante = input("Ingresa un estudiante: ")
    estudiantes.append(nuevoestudiante)
    print("El estudiante se ha agregado correctamente.")


def insertar():
    nuevo1 = input("Ingresa un estudiante: ")
    posicion = int(input("Ingresa la posicion donde quieres insertar: "))
    estudiantes.insert(posicion, nuevo1)
    print("Se ha agregado correctamente.")


def modificar():
        posicion1 = int(input("Ingresa la posicion que quieres modificar: "))
        if 0 <= posicion1 < len(estudiantes):
            nuevo2 = input("Ingresa el nuevo valor: ")
            estudiantes[posicion1] = nuevo2
            print("Tu arreglo modificado:", estudiantes)
        else:
            print("Posición inválida.")
   
        print("Número inválido.")



def eliminar():
    posicion2 = int(input("Ingresa la posicion que quieres eliminar: "))
    estudiantes.pop(posicion2)
    print("Se ha eliminado correctamente.")


def eliminar1():
    Nombre = input("Ingresa el nombre del alumno que quieres eliminar: ")
    estudiantes.remove(Nombre)
    print("Alumno eliminado correctamente.")


def recorrer():
    for i in range(len(estudiantes)):
        print("La posicion es:", i)
        print("El estudiante es:", estudiantes[i])


def ordenar():
    estudiantes.sort()
    print(estudiantes)


def ordenar1():
    estudiantes.sort(reverse=True)
    print(estudiantes)


def mostrar():
    print("La lista de estudiantes es:", estudiantes)


while True:
    print("Menu principal:")
    print("1.- Agregar un nuevo estudiante")
    print("2.- Insertar un nuevo estudiante")
    print("3.- Editar un estudiante")
    print("4.- Eliminar un estudiante por posicion")
    print("5.- Eliminar un estudiante por su nombre")
    print("6.- Recorrido de estudiantes")
    print("7.- Ordenar en orden alfabetico")
    print("8.- Ordenar en orden descendiente")
    print("9.- Mostrar estudiantes")
    print("10.- Salir")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        agregar()
    elif opcion == "2":
        insertar()
    elif opcion == "3":
        modificar()
    elif opcion == "4":
        eliminar()
    elif opcion == "5":
        eliminar1()
    elif opcion == "6":
        recorrer()
    elif opcion == "7":
        ordenar()
    elif opcion == "8":
        ordenar1()
    elif opcion == "9":
        mostrar()
    elif opcion == "10":
        print("Programa finalizado.")
        break
    else:
        print("Opcion invalida.")

        
    