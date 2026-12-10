ARELI GARNICA

# estructura estatica


nombre2 = []
edad2 = []


capacidad_nombres = 7
capacidad_edad = 7


def insertar_nombre():
    cantidad = int(input("¿Cuántos nombres quieres ingresar?: "))

    for i in range(cantidad):

        if len(nombre2) < capacidad_nombres:
            nombre = input("Ingresa un nombre: ")
            nombre2.append(nombre)

        else:
            print("Se alcanzó la capacidad máxima de nombres.")
            break

    print("Los nombres finales son:", nombre2)


def insertar_edad():
    cantidad = int(input("¿Cuántas edades quieres ingresar?: "))

    for i in range(cantidad):

        if len(edad2) < capacidad_edad:
            edad = int(input("Ingresa una edad: "))
            edad2.append(edad)

        else:
            print("Se alcanzó la capacidad máxima de edades.")
            break

    print("Las edades finales son:", edad2)

# estructura dinamica

nombre3 = []
correo8 = []
telefono = []


def insertar_nombres():
    cantidad = int(input("¿Cuántos nombres quieres ingresar?: "))

    for i in range(cantidad):
        nombre = input("Ingresa un nombre: ")
        nombre3.append(nombre)

    print("Nombres:", nombre3)


def correoelectronico():
    cantidad = int(input("¿Cuántos correos electrónicos quieres ingresar?: "))

    for i in range(cantidad):
        correo = input("Ingresa un correo electrónico: ")
        correo8.append(correo)

    print("Correos:", correo8)


def telefono1():
    cantidad = int(input("¿Cuántos números quieres ingresar?: "))

    for i in range(cantidad):
        numero = input("Ingresa un número: ")
        telefono.append(numero)

    print("Teléfonos:", telefono)


while True:

    print("Menu")
    print("1.- Estructura estática")
    print("2.- Estructura dinámica")
    print("3.- final ")


    opcion = input("Elige una opción: ")

    if opcion == "1":

        print("estructura estatica")

        insertar_nombre()
        insertar_edad()

    elif opcion == "2":

        print("Estructura dinamica")

        insertar_nombres()
        correoelectronico()
        telefono1()

    elif opcion=="3":
        print("final")
        break

    else:

        print("Opción no válida.")

