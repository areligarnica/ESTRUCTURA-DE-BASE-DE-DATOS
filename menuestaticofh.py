nombre=[]
def nombred():

 nombres = int(input("Ingresa cuantos nombres deseas agregar: "))
 for i in range(nombres):
   alumnos = input("Ingresa el nombre: ")
   nombre.append(alumnos)

correo=[]
def correos():
 cantidad = int(input("Ingresa cuantos correos deseas agregar: "))
 for i in range(cantidad):
    corr = input("Ingresa el correo: ")
    correo.append(corr)

telefono=[]
def cel():
  cantidad1 = int(input("Ingresa cuantos numeros telefonicos deseas agregar: "))
  for i in range(cantidad1):
    tel = int(input("Ingresa el telefono: "))
    telefono.append(tel)

nombree= []
def estatican():
 capacidad = int(input("Ingresa la capacidad de datos que deseas: "))
 print("Los nombres son: ",nombree)

 numero = int(input("Ingresa cuantos nombres quieres agregar: "))
 for i in range(numero):


  if len(nombree) < capacidad: 
    nombre1 = input("Ingresa un nuevo nombre: ")
    nombree.append(nombre1)
  else:
    print("No hay lugar disponible")



edade= []
def estaticae():
 capacidad2 = int(input("Ingresa la capacidad de datos que deseas: "))
 print("Las edades son: ",edade)

 numero1 = int(input("Ingresa cuantas edades quieres agregar: "))
 for i in range(numero1):


  if len(edade) < capacidad2: 
    nombre2 = input("Ingresa una nueva edad: ")
    edade.append(nombre2)
  else:
    print("No hay lugar disponible")




while True:
 print("-----MENU PRINCIPAL-----")
 print("1.-Estructura estatica   ")
 print("2.-Estructura dinamica ")


 opcion = input("SELECCIONA UNA OPCION: ")

              
 if opcion == "1":

   while True:
     print("Que deseas agregar  ")    
     print("1.-Nombre ")
     print("2.- Edad")
   
     opcion = input("SELECCIONA UNA OPCION: ")
   
     if opcion == "1":
        estatican()
        print(nombree)
        break
     elif opcion == "2":
        estaticae()
        print(edade)
        break
     else:
         print("VALOR INCORRECTO")
   
 elif opcion == "2":
     while True:
       print("Que deseas agregar  ")    
       print("1.-Nombre  ")
       print("2.- Correo")
       print("3.- Telefono")
   
       opcion = input("SELECCIONA UNA OPCION: ")
   
       if opcion == "1":
          nombred()
          print(nombre)
          
          while True:
               print("Quieres agregar mas  ")    
               print("1.-Si  ")
               print("2.- No")
   
               opcion = input("SELECCIONA UNA OPCION: ")
   
               if opcion == "1":
                  nombred()
                  print(nombre)
                  break
               elif opcion == "2":
                  print(nombre)
                  break
               else:
                  print("VALOR INCORRECTO")
       elif opcion == "2":
          correos()
          print(correo)
        
          while True:
               print("Quieres agregar mas  ")    
               print("1.-Si  ")
               print("2.- No")
   
               opcion = input("SELECCIONA UNA OPCION: ")
   
               if opcion == "1":
                  correos()
                  print(correo)
                  break
               elif opcion == "2":
                  print(correo)
                  break
               else:
                  print("VALOR INCORRECTO")  
       elif opcion == "3":
         cel()
         print(telefono)
         
         while True:
               print("Quieres agregar mas  ")    
               print("1.-Si  ")
               print("2.- No")
   
               opcion = input("SELECCIONA UNA OPCION: ")
   
               if opcion == "1":
                  cel()
                  print(telefono)
                  break
               elif opcion == "2":
                  print(telefono)
                  break
               else:
                  print("VALOR INCORRECTO")                         
       else:
         print("VALOR INCORRECTO")
 