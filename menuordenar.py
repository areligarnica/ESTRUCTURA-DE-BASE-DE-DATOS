ARELI GARNICA

while True:
    print ("Menu")
    print ("1.-Numeros de menor a mayor")
    print ("2.-Numeros de mayor a menor ")
    print ("3.-Palabras de la A a la Z ")
    print ("4.-Palabras de la Z a la A")

    opcion = input("Selecciona una opcion: ")
    if opcion =="1":
    #Ordenar

        numeros=[]   
        for i in range(5):
          num=int(input("Ingresa un numero:"))
          numeros.append(num)
        print(numeros)
        numeros.sort()    
        print("Tu lista final ordenada de numeros es:",numeros)

    elif opcion =="2": 
    
        numeros1=[]     
        for i in range (5):
          num1= int(input("Ingresa un numero:"))
          numeros1.append(num1)
        print(numeros1)
        numeros1.sort(reverse=True)
        print("Tu lista final ordenada de numeros es:",numeros1)

    elif opcion =="3":
    
        palabras=[]
        for i in range(5):
           palabra=input("Ingresa una palabra:")
           palabras.append(palabra)
        print(palabras)
        palabras.sort()
        print("Tu lista final ordenada de palabras es:",palabras)

    elif opcion =="4":
        palabras1=[]
        for i in range(5):
           palabra1=input("Ingresa una palabra:")
           palabras1.append(palabra1)
        print(palabras1)
        palabras1.sort(reverse=True)
        print("Tu lista final ordenada de palabras es:",palabras1)
        break

