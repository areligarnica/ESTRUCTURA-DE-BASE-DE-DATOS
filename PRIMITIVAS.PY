edad = int( input ("ingresa tu edad:"))

nombre=["Jesus","Juan","Javier","Pedro","Luis","Eliseo"]

nombre.insert(2,edad)
print(nombre)

datos=[]
datos.append(input("Ingresa tu nombre:"))
datos.append(int(input("ingresa tu edad:")))
datos.append(input("ingresa tu hobbie:"))
datos.append(input("ingresa tu numero de telefono:"))
datos.append(input("Ingresa tu carrera:"))
datos.append(input("ingresa tu numero de control:"))
datos.append(input("ingresa tu materia favorita  :"))
datos.append(int(input("ingresa tu calificacion:")))
datos.append(input("ingresa tu comida favorita:"))
datos.append(int(input("ingresa tu años de uni:")))

print ("Mi datos personales son:")
print (datos)

datos.insert(5,input("ingresa tu promedio:"))
print(datos)

