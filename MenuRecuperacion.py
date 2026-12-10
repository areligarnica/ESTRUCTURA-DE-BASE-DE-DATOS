ARELI GARNICA
estudiantes = []

def lista():
    estudiantes = input("Ingresa los nombres separados por espacio: ").split()

    print("Los estudiantes son:")
    for estudiante in estudiantes:
        print(estudiante)


def busqueda():
    alumnos = ["yael","susy","luis","martin","fatima"]

    buscar = input("Ingresa el nombre que quieres buscar: ")
    if buscar in alumnos:
        print("Alumno encontrado")
    else:
        print("Alumno no encontrado")


def diccionario():

    Fecha = {
        1: {"Apellido": "Vasques", "Año": 2001, "Lugar": "Nejapa"},
        2: {"Apellido": "Romero", "Año": 2009, "Lugar": "El camaron"},
        3: {"Apellido": "Garnica", "Año": 1995, "Lugar": "San Carlos"}
    }

    matricula = int(input("Ingresa la matricula: "))

    if matricula in Fecha:
        print("Datos del estudiante")
        print("Apellido:", Fecha[matricula]["Apellido"])
        print("Año:", Fecha[matricula]["Año"])
        print("Lugar:", Fecha[matricula]["Lugar"])
    else:
        print("NO EXISTE")
    



def archivo():

    archivo=open("prueba.txt","r")
    datos=archivo.readlines()

    print("datos recuperados")

    for  dato in datos:
        print(dato.strip())
        archivo.close()



while True:
    print("MENU PRINCIPAL")
    print("1.-Lista")
    print("2.-Busqueda")
    print("3.-Diccionario")
    print("4.-archivo")
    print("5.-SALIR")
    lista

    opcion=input("Elige una opcion:")  
    if opcion=="1":        
        lista()
    
    elif opcion == "2":
        busqueda()
    
    elif opcion == "3":
        diccionario()
                
    elif opcion == "4":
        archivo() 
    
    elif opcion =="5":
        print("Programa Finalizado")
        break
    else:
        print("OPCION INVALIDA")
    
        



    

