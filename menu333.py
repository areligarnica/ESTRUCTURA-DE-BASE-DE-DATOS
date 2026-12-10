ARELI GARNICA

while True:
    print("-Menu principal")
    print("1.- Encontrar si un numero es primo o no")
    print("2.- Factor basico de un numero")
    print("3.- Factorizar numeros primos")
    print("4.- Factores automatica")
    print("5.- RSA")
    print("6.- Cifrado")
    print("7.- Descifrado")
    print("8.- Encriptar numero")
    print("9.- Contraseña")
    print("10.- Reverso")
    print("11.- Generar numeros primos")

    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
        n = int(input("Ingresa un valor numerico: "))
        primo = True

        for i in range(2, n):
            if n % i == 0:          #%diferente de 
                primo = False

        if primo:
            print("Es primo")
        else:
            print("No es primo")

    elif opcion == "2":
        n = int(input("Ingresa un valor numerico: "))
        print("Los factores de:", n)

        for i in range(1, n + 1):
            if n % i == 0:
                print(i)

    elif opcion == "3":
        n = int(input("Ingresa un valor numerico: "))
        d = int(input("Ingresa valor divisible: "))

        print("Factores primos de:", n)

        while n > 1:
            if n % d == 0:
                print(d)
                n = n // d
            else:
                d += 1

    elif opcion == "4":
        numero = int(input("Ingresa un numero: "))

        for i in range(2, numero):
            if numero % i == 0:
                print(i, "Es un factor")

    elif opcion == "5":
        p = int(input("Ingresa un valor numerico: "))
        q = int(input("Ingresa valor multiplicativo: "))

        n = p * q
        print("Valor de n:", n)

    elif opcion == "6":
        texto = input("Ingresa texto: ")
        resultado = ""

        for letra in texto:
            resultado += chr(ord(letra) + 2)

        print("Texto cifrado:", resultado)

    elif opcion == "7":
        texto = input("Ingresa un texto: ")
        resultado = ""

        for letra in texto:
            resultado += chr(ord(letra) - 2)

        print("Texto descifrado es:", resultado)

    elif opcion == "8":
        numero = int(input("Ingresa un numero para poder cifrar: "))
        clave = 10

        cifrado = numero + clave
        print("El cifrado es:", cifrado)

        descifrado = cifrado - clave
        print("Descifrado es:", descifrado)

    elif opcion == "9":
        contraseña = "Admin1"
        clave = input("Ingresa tu contraseña: ")

        if clave == contraseña:
            print("Acceso correcto")
        else:
            print("Acceso denegado")

    elif opcion == "10":
        texto = input("Ingresa una palabra: ")

        cifrado = texto[::-1]
        print("Reverso:", cifrado)

        descifrado = cifrado[::-1]
        print("cifrado:", descifrado)

    elif opcion == "11":
        for numero in range(2, 20):
            primo = True

            for i in range(2, numero):
                if numero % i == 0:
                    primo = False

            if primo:
                print(numero)
