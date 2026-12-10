ARELI GARNICA
#Estructura estatica
capacidad = 3
azteca = []
print("Los aficionados son:",azteca)

numero = int(input("Ingresa cuantos aficionados:"))
for i in range (numero):

 

 if len(azteca)< capacidad:
    nombre= input("Ingresa un aficionado:")
    azteca.append(nombre)
else:
    print("Ya no hay lugar")
    nombre1 =input("Ingresa un aficionado colado:")
    azteca.append(nombre1)
    print("Colado")

print("Los aficionados finales son:",azteca)

print("........................................................")

#Estructura dinamica
tics=[]
def Insertar():


 nombre5=int(input("Ingresa cuantos estudiantes quieres meter:"))
 for i in range (nombre5):
   
   nombre6=input("Ingresa un nombre:")
   tics.append(nombre6)
print(tics)

while True:
   print("Quieres agregar otro nombre")
   print("1.-Si")
   print("2.-No")
    

   opcion = input("Elige una opcion:")

   if opcion =="1":
        Insertar()
        break
   elif opcion =="2":
        print(tics)
   else:
        print("Error")
        break
print (tics)

