ARELI GARNICA
palabras=["arbol","carlos","pedro"]
buscar=input("Ingresa la palabra a buscar:")

inicio= 0
fin=len(palabras)

while inicio<= fin and buscar >= palabras [inicio] and buscar <= palabras[fin]:
    var_inicio=ord(palabras[inicio][0])
    var_fin=ord(palabras[fin][0])
    var_buscar=ord(buscar[0])

    if var_fin ==var_inicio:
        pors=inicio
    else:
        pos= inicio+ ((var_buscar - var_inicio)*(fin - inicio )//(var_fin - var_inicio))

    if palabras[pos]== buscar:
        print("palabra encontrada en posicion",pos)
        break
    elif palabras[pos]<buscar:
        inicio = pos + 1
    else:
        fin = pos -1
else:
    print("palabras no encontrada")

     
