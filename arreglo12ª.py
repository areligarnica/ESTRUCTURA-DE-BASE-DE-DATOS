#modificaciones
numeros=[]
for i in range(7):
    numero=int(input("ingresa un numero:"))
    numeros.append(numero)
print(numeros)
posicion=int(input("Ingresa la posicion que quieres modificar:"))
nuevo=input("ingresa el nuevo valor:")
numeros[posicion]= nuevo
print("Arreglo modificado", numeros)


palabras = []
for i in range(8):
    palabra=input("Ingresa una palabra")
    palabras.append(palabra)
print (palabras)
posicion1=int(input("Ingresa la posicion que quieres modificar:"))
nuevo1=input("ingresa el nuevo valor:")
palabras[posicion1]= nuevo1
print("Arreglo modificado", palabras)


juntar=[]
for i in range(9):
    junta=input("Ingresa letras o signos<:")
    juntar.append(junta)
print (juntar)
posicion2=int(input("Ingresa la posicion que quieres modificar:"))
nuevo2=input("ingresa el nuevo valor:")
juntar[posicion2]= nuevo2
print("Arreglo modificado", juntar)
print(juntar)


frutas=[]
for i in range(5):
    fruta=input("ingresa una fruta:")
    frutas.append(fruta)
print(frutas)

posicion3=int(input("Ingresa la posicion que quieres modificar:"))
nuevo3=input("ingresa el nuevo valor:")
frutas[posicion3]= nuevo3
print("Arreglo modificado",frutas)

#recorrer
materias =[]
for i in range(5):
    asignatura=input("Ingresa la materia:")
    materias.append(asignatura)
print(materias)
print("Recorrido")
for asignatura in materias:
    print(asignatura)