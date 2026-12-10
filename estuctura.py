capacidad=5
nombre2=[]
edad2=[]

#Estructura estatica
def mostrar_nombres():
    print("Los nombres son:",nombre2)

def mostrar_edades():
   print("las edades son:", edad2)
   

     
#Estructura dinamica
nombre3= []
def insertar():
   cantidad = int(input("Cuantos nombres quieres ingresar:"))
   for i in range (cantidad):
    nombre= input("Ingresa un nombre:")
    nombre3.append(nombre)
 
   

correo8=[]
def correoelectronico():
      
   cantidad=int(input("Ingresa cuantos correos quieres ingresar:"))
   for i in range (cantidad):

    correo = input("Ingresa un nombre:")
    correo8.append(correo)
    
 



telefono= []
def telefono1():
   cantidad= int(input("ingresa cuentos numeros quieres ingresar: "))
   for i in range(cantidad):
      numero= int(input("Ingresa un numero: "))
      telefono.append(numero)



while True:
   print ("Menu")
   print ("1.-Estructura estatica")
   print ("2.-Estructura dinamica")
   print("3.-Salir")


   opcion = (input("elige una opcion: "))

   if opcion =="1":
      cantidad_nombres=int(input("¿cuantos nombres quieres ingresar:"))
      
      for i in range(cantidad_nombres):

         if len(nombre2) < capacidad:
            nombre = input("Ingresa un nombre: ")
            nombre2.append(nombre)
         else:
            print("Capacidad máxima alcanzada")
            break

      cantidad_edades = int(input("¿Cuántas edades deseas ingresar?: "))

      for i in range(cantidad_edades):

         if len(edad2) < capacidad:
            edad = int(input("Ingresa una edad: "))
            edad2.append(edad)
         else:
            print("Capacidad máxima alcanzada")
            break

         mostrar_nombres()
         mostrar_edades()

   elif opcion == "2":

        insertar()
        correoelectronico()
        telefono1()

        print("DATOS REGISTRADOS")
        print("Nombres:", nombre3)
        print("Correos:", correo8)
        print("Teléfonos:", telefono)

   elif opcion == "3":

      print("Programa finalizado")
      break
   else:

      print("Opción incorrecta")

   