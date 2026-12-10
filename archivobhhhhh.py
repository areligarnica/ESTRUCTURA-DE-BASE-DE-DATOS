archivo=open("prueba.txt","r")
datos=archivo.readlines()

print("datos recuperados")

for  dato in datos:
    print(dato.strip())
archivo.close()
