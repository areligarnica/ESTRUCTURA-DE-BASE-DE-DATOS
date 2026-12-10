ARELI GARNICA
#Estructura estatica

nombre2= []
def nombre1():
 print("Los nombres son:",nombre2)

nombre7= int(input("Ingresa cuantos nombres quieres ingresar:"))
for i in range (nombre7):

 capacidad=int(input ("Ingresa la capacidad que quieres agregar:"))
 if len(nombre2)< capacidad:
    nombre1= input("Ingresa un nombre:")
    nombre2.append(nombre1)
    break
else:
    
  print("Los nombres finales son:",nombre2)

edad2=[]
def edad5():
 print("La edad es:",edad2)
capacidad=int(input("Ingresa la capacidad que quieres agregar:"))

edad4=int(input("Ingresa cuantos nombres quieres ingresar:"))
for i in range (edad4):
 

 if len(edad2)< capacidad:
    edad1= input("Ingresa un nombre:")
    edad2.append(edad1)
    break
else:

 print("Las edades finales son:",edad2)
  
#Estructura dinamica


 nombre3= []
def insertar():
 nombre5= int(input("ingresa cuantos nombres quieres ingresar: "))
 for i in range(nombre5):
  nombre6= input("Ingresa un nombre: ")
  nombre3.append(nombre6)

insertar()
print(nombre3)

correo8= []
def correoelectronico():
 correo4 = int(input("ingresa cuentos correos electronicos quieres ingresar : "))
 for i in range(correo4):
  correo5 =int( input("Ingresa un correo electronico: "))
  correo8.append(correo5)


correoelectronico()
print (correo8)

telefono= []
def telefono1():
 telefono3 = int(input("ingresa cuentos numeros quieres ingresar: "))
 for i in range(telefono3):
  telefono5= int(input("Ingresa un numero: "))
  telefono.append(telefono5)

telefono1()
print (telefono)




while True:
  print ("Menu")
  print ("1.-Estructura estatica")
  print ("2.-Estructura dinamica")


  opcion = (input("elige una opcion: "))

  if opcion =="1":
     nombre1()
     edad5()

  elif opcion =="2": 
      insertar()
      correoelectronico()
      telefono1()
    
      break
  elif opcion == "2":
     print (nombre3)
     print (correo8)
     print (telefono)
  else:
     print ("error")
     break
print (nombre3)
print (correo8)
print (telefono)
