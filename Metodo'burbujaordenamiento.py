#metodo burbuja -bubble sort

numeros=[int(x)for x in  input("Ingresa los numeros separados con espacio:").split()]
for i in range (len(numeros)):
    for j  in range(len(numeros)-1):
        if numeros[j]> numeros[j+1]:
            aux =numeros[j]
            numeros[j]=numeros [j+ 1]
            numeros[j+ 1] =aux
print("lista ordenada:",numeros)

