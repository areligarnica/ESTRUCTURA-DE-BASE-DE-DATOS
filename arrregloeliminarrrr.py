while True:
    print ("Menu")
    print ("1.-Calificaciones")
    print ("2.-Productos ")
    print ("3.-Estudiantes ")
    print ("4.-Peliculas")
    print("5.-canciones")
    print("6.-Salir")

    opcion = input("Selecciona una opcion: ")

    if opcion =="1":
        calificaciones =[]
       
        for i in range(6):
           calificacion=int(input("ingresa una calificacion:"))
           calificaciones.append(calificacion)

        print("las calificaciones  son:",calificaciones)       
        posicion=int(input("ingresa la posicion :"))
        nuevovalor=int(input("ingresa la nueva calificacion:"))
        calificaciones[posicion]= nuevovalor
        print("las calificaciones editadas son:",calificaciones)
        for calificacion in calificaciones:
         print (calificacion)
          
    
    elif opcion =="2" :   
        productos=[]   
        #solicitar 10  productos al usuario
        for i in range(10):
            producto= input("ingresa un producto:")
            productos.append(producto)

        print("Los productos son:",productos)
        print("productos regristados en lista es :")
        for producto in productos:
            print (producto)
        

    elif opcion =="3" :  

        estudiantes=[]  

        for i in range(10):
            nombre=input("ingresa el nombre del estudiante:")
            estudiantes.append(nombre)
             #mostrar arreglo original
        print("los nombres de los estudiantes son:",estudiantes)
             
        nuevo =input ("ingresa a un nuevo estudiante:")
        posicion1=int(input("ingresa la posicion:"))

        estudiantes.insert(posicion1,nuevo)

        print ("Los estudiantes finales son:",estudiantes)
       

    elif opcion =="4":
        peliculas=[] 
        for i in range(10):
            pelicula1=input("Ingresa el nombre de la pelicula:")
            peliculas.append(pelicula1)
        
        nuevo1=input("ingresa otra pelicula:")
        posicion=int(input("ingresa la posicion donde la quieres insertar :"))
        peliculas.insert(posicion,nuevo1) 

        print("las peliculas son:",peliculas)
        for pelicula in peliculas:
            print(pelicula)

        


    elif opcion=="5":
        canciones=[]

        print ("1.-agregar cancion")
        print ("2.-Eliminar cancion")

        opcion=input("Elige una opcion:")
    
        if opcion == "1":
            for i in range(10):
                play=input("ingresar una cancion:")
                canciones.append(play)

            print("Tu lista final de musica es:",canciones)


        if opcion =="2":
            for i in range(10):
                play=input("ingresar una cancion:")
                canciones.append(play)
         
            print("Tu lista final de musica es:",canciones)
            valor=int(input("ingresa la posicion que quieres eliminar:"))
            canciones.pop(valor)
            print("Tu lista final de musica es:",canciones)
    elif opcion=="6": 
        print("programa finalizado")  
        break
    else:
        print("opcion invalida") 