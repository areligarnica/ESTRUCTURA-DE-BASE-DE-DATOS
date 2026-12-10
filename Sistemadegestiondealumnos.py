Alumnos = []

while True:
    print("\nMenu")
    print("1.- Agregar Alumno")
    print("2.- Insertar Alumno")
    print("3.- Eliminar Alumno por Nombre")
    print("4.- Eliminar Alumno por posicion")
    print("5.- Mostrar Alumnos")
    print("6.- Buscar Alumno")
    print("7.- Salir")

    opcion = input("Selecciona una opcion: ")

    
    if opcion == "1":
        Alumno = input("Ingresa un Alumno: ")
        Alumnos.append(Alumno)
        print("Los alumnos son:", Alumnos)

    elif opcion == "2":
        nuevo = input("Ingresa un nuevo Alumno: ")
        posicion1 = int(input("Ingresa la posicion: "))

        Alumnos.insert(posicion1, nuevo)
        print("Los alumnos son:", Alumnos)

  
    elif opcion == "3":
        Nombre = input("Ingresa el nombre del alumno que quieres eliminar: ")

        if Nombre in Alumnos:
            Alumnos.remove(Nombre)
            print("Alumno eliminado correctamente.")
        else:
            print("El alumno no se encuentra en la lista.")

        print("Tu lista final es:", Alumnos)

   
    elif opcion == "4":
        try:
            valor = int(input("Ingresa la posicion que quieres eliminar: "))

            if 0 <= valor < len(Alumnos):
                eliminado = Alumnos.pop(valor)
                print("Alumno eliminado:", eliminado)
                print("Tu lista final es:", Alumnos)
            else:
                print("La posicion no existe.")

        except ValueError:
            print("Debes ingresar un numero.")

    elif opcion == "5":
        if len(Alumnos) == 0:
            print("No hay alumnos registrados.")
        else:
            print("Lista de alumnos:")

            for i, alumno in enumerate(Alumnos):
                print(i, "-", alumno)

    
    elif opcion =="6":
        BuscarAlumno = input("Ingresa el nombre del alumno que buscas: ")

        if BuscarAlumno in Alumnos:
            posicion = Alumnos.index(BuscarAlumno)
            print("El alumno se encuentra en la posicion:", posicion)
        else:
            print("El alumno no se encuentra en la lista.")

    
    elif opcion =="7":
            print("Programa terminado.")
            break