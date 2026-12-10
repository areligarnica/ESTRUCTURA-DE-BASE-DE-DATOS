ARELI GARNICA

nombre=[]
correo=[]

def agregar():
    nuevonombre = input("Ingresa un nombre: ")
    nombre.append(nuevonombre)
    print("El nombre se ha agregado correctamente.")

def agregarcorreo():
    nuevocorreo=int( input("Ingresa un correo: "))
    correo.append(nuevocorreo)
    print("El correo se ha agregado correctamente.")

def modificar():
        posicion1 = int(input("Ingresa la posicion que quieres modificar: "))
        if 0 <= posicion1 < len(nombre):
            nuevo2 = input("Ingresa el nuevo valor: ")
            nombre[posicion1] = nuevo2
            print("Tu arreglo modificado:", nombre)
        else:
            print("Posición inválida.")

def modificarcorreo():
        posicion2 = int(input("Ingresa la posicion que quieres modificar: "))
        if 0 <= posicion2 < len(correo):
            nuevo2 = input("Ingresa el nuevo valor: ")
            correo[posicion2] = nuevo2
            print("Tu arreglo modificado:", correo)
        else:
            print("Posición inválida.")

def eliminar():
    Eliminarnombre = input("Ingresa el nombre  que quieres eliminar: ")
    nombre.remove(Eliminarnombre)
    print("Nombre eliminado correctamente.")

def eliminarcorreo():
    eliminarcorreo =int( input("Ingresa el correo  que quieres eliminar: "))
    correo.remove(eliminarcorreo)
    print("correo eliminado correctamente.")

     
def ordenar():
    ordenarnombre=input("Ingresa una palabra:")
    nombre.append(ordenarnombre)
    print(nombre)
    nombre.sort()
print("Tu lista final ordenada de palabras es:",nombre)

def ordenarcorreo():
    ordenarcorreo=input("Ingresa una palabra:")
    correo.append(ordenarcorreo)
    print(correo)
    correo.sort()
    print("Tu lista final ordenada de palabras es:",correo)

def mostrar():
    
    print("La lista de estudiantes es:",nombre)


def estatica():
 capacidad = int(input("Ingresa la capacidad de datos que deseas: "))
 print("Los nombres son: ",nombre)

 numero = int(input("Ingresa cuantos nombres quieres agregar: "))
 for i in range(numero):


  if len(nombre) < capacidad: 
    nombre1 = input("Ingresa un nuevo nombre: ")
    nombre.append(nombre1)
  else:
    print("No hay lugar disponible")




def correo1():
 capacidad2 = int(input("Ingresa la capacidad de datos que deseas: "))
 print("Las edades son: ",nombre)

 numero1 = int(input("Ingresa cuantas edades quieres agregar: "))
 for i in range(numero1):


  if len(correo) < capacidad2: 
    correo2 = input("Ingresa una nueva edad: ")
    correo.append(correo2)
  else:
    print("No hay lugar disponible")


def nombre2():

 nombres = int(input("Ingresa cuantos nombres deseas agregar: "))
 for i in range(nombres):
   alumnos = input("Ingresa el nombre: ")
   nombre.append(alumnos)


def correos():
 cantidad = int(input("Ingresa cuantos correos deseas agregar: "))
 for i in range(cantidad):
    corr = input("Ingresa el correo: ")
    correo.append(corr)

     
while True:
    print("Menu principal:")
    print("1.- Elementos")
    print("2.- Estructura")

    opcion = input("Elige una opcion: ")

    if opcion == "1":

     while True:
      print("Selecciona una opcion:")    
      print("1.-Agregar")
      print("2.-Modificar")
      print("3.-Eliminar posicion")
      print("4.-Ordenar(A-Z)")
      print("5.-Mostrar")
      opcion = input("Selecciona una opcion: ")


      if opcion == "1":
         
       while True:
        print("Selecciona una opcion:")    
        print("1.-Nombre")
        print("2.-Correo")
            
        opcion = input("Selecciona una opcion: ")
   
        if opcion == "1":
            agregar()
            print(nombre)
            break
        elif opcion == "2":
            agregarcorreo()
            print(correo)
            break
        else:
            print("Valor incorrecto")
            
    elif opcion =="2":
        while True:
           print("Selecciona una opcion:")    
           print("1.-Nombre")
           print("2.-Correo")
           break
        opcion = input("Selecciona una opcion: ")
           
    if opcion == "1":
            modificar()
            print(nombre)
            break
    elif opcion == "2":
            modificarcorreo()
            print(correo)
            break


    elif opcion =="3":
        while True:
            print("Selecciona una opcion:")    
            print("1.-Nombre")
            print("2.-Correo")
    opcion = input("Selecciona una opcion: ")
           
    if opcion == "1":
        eliminar()
        print(nombre)
        break
    elif opcion == "2":
        eliminarcorreo()
        print(correo)
        break


    while True:
        print("Selecciona una opcion:")    
        print("1.-Nombre")
        print("2.-Correo")
        break
    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
        ordenar()
        print(nombre)
        break
    elif opcion == "2":
        ordenarcorreo()
        print(correo)
        break

    elif opcion == "2":
        while True:
            print("SELECCIONA UNA OPCION : ")    
            print("1.-Estatica")
            print("2.-Dinamica")
            print("3.-Mostrar")
         
    opcion = input("SELECCIONA UNA OPCION: ")
         
    if opcion == "1":
        estatica()
        print(nombre)
                
    while True:
        print("Quieres agregar mas  ")    
        print("1.-Si  ")
        print("2.- No")
         
        opcion = input("SELECCIONA UNA OPCION: ")
         
        if opcion == "1":
            estatica()
            print(nombre)
            break
        elif opcion == "2":

            print(estatica)
            print(correo)
            break
       
    
    while True:
        print("Quieres agregar mas  ")    
        print("1.-Si  ")
        print("2.- No")
         
        opcion = input("SELECCIONA UNA OPCION: ")
         
        if opcion == "1":
            nombre2()
            print(nombre)
            break
        elif opcion == "2":
            correos()
            print(correo)
            break

        elif opcion == "3":
            mostrar()

        else:
          print("Opcion invalida")       

             
         
         
      









       
      
              
     

    
