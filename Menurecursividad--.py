recursividad=[]
def cuenta_regresiva(n):
    if n <=0:
        print("Inicio")
    else:
        print(n)
        cuenta_regresiva(n-1)

def sumar(n):
    if n == 0:
        return 0
    return n + sumar  ( n-1)


def factorial(X):
    if X== 0 or X ==1:
        return 1
    return X *factorial(X-1)

                                                      
def palindromo(texto):
    texto = texto.lower().replace(" ","")               
    if len (texto)<= 1:
        return True
    if texto[0] !=texto[-1]:
        return False
    return palindromo(texto[1:-1])
 


def  invertir(texto1):
    if len (texto1)<= 1:
        return texto1
    return invertir (texto1[1:]) + texto1[0]


def potencia(base,exponente):
    if exponente == 0:
        return 1
    return base* potencia(base,exponente-1)

def suma_numeros(n):
    if n <= 0:
        return 0
    return n + suma_numeros(n-1)

def sumar_lista(lista):
    if not lista:
        return 0
    return lista[0] + sumar_lista(lista[1:])

def mcd(a,b):
    if b == 0:
        return a 
    return mcd(b,a % b)

def sumar_digitos(num):
    if num ==0:
        return 0
    return(num % 10) + sumar_digitos(num//10)

def decimal_binario(dec):
    if dec< 2:
        return str(dec)
    return decimal_binario(dec// 2 )+ str(dec % 2)

class Nodo:
    def __init__(self, valor,izq=None,der=None):
        self.valor,self.izq,self.der=valor,izq,der

def recorrer_inorden(nodo):
    if nodo is None:
            return
    
    recorrer_inorden( nodo.izq)
    print(nodo.valor, end=" ")
    recorrer_inorden(nodo.der)

def sumar_entradas():
    dato=input("Ingresa un numero o (escribe fin para terminar)")
    if dato.lower() =="fin":
        return 0
    
    return int (dato)+ sumar_entradas()

def pedir_clave(intentos=3):
    if intentos ==0:
        print("cuenta bloqueada")#f es tipo salto de linea
        return False
    
    clave=input (f"Ingresa la contraseña({intentos})intentos):")
    if clave =="12345":
        print("acceso otorgado")
        return True
    
    return pedir_clave(intentos-1)

def eliminar_vocales(texto):
    if not texto:
        return""
    if texto[0].lower()in "aeiou":
        return eliminar_vocales(texto[1:])
    return texto[0]+ eliminar_vocales(texto[1:])


while True:
    print("menu RECURSIVIDAD")
    print("1.- cuenta regresiva")
    print("2.- sumar")
    print("3.- factorial")
    print("4.- palindromo")
    print("5.- invertir texto")
    print("6.- potencia")
    print("7.-suma de numeros")
    print("8.-sumar lista")
    print("9.-mcd")
    print("10.-sumar digitos")
    print("11.-decimal binario")
    print("12.-arbol recorrido")
    print("13.-sumar entradas")
    print("14.-pedir clave")
    print("15.-eliminar vocales")
    print("16.-Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        n = int(input("Ingresa un valor numerico: "))
        recursividad.append(n)
        cuenta_regresiva(n)

    elif opcion == "2":
        n = int(input("Ingresa un número: "))
        recursividad.append(n)
        print("La suma es:", sumar(n))

    elif opcion == "3":
        X = int(input("Ingresa un numero: "))
        recursividad.append(X)
        print("El factorial es:", factorial(X))

    elif opcion == "4":
        texto = input("Ingresa una palabra o frase: ")
        recursividad.append(texto)
        print("palindromo:", palindromo(texto))

    elif opcion == "5":
        texto = input("Ingresa un texto: ")
        recursividad.append(texto)
        print("texto invertido:", invertir(texto))

    elif opcion == "6":
        base =int(input("Ingresa la base:"))
        exponente=int(input("Ingresa el exponente:"))
        recursividad.append((base, exponente))
        print("Resultado:", potencia(base, exponente))

    elif opcion =="7":
        x=int(input("ingresa un numero:"))
        recursividad.append(x)
        print("la suma es:",suma_numeros(x))

    elif opcion=="8":
        p=input("Ingresa numeros separados por un espacio:")
        lista=[int(x)for x in p.split()]
        recursividad.append(lista)
        print("la suma es:",sumar_lista(lista))

    elif opcion=="9":
        a=int(input("ingresa el numero a:"))
        b=int(input("ingresa el numero b:"))
        recursividad.append(a)
        recursividad.append(b)

        print("el mcd es:",mcd(a,b))

    elif opcion=="10" :
        s= int(input("ingresa un numero:"))
        recursividad.append(s)
        print("la suma de los digitos es",sumar_digitos(s))

    elif opcion=="11":
       deci=int(input("ingresa el numero decimal:"))
       recursividad.append(deci)
       print( "el numero decimal binario",decimal_binario(deci))


    elif opcion=="12":
       n1 =int(input("Ingresa el nodo raiz:"))
       n2=int(input("Ingresa el nodo izquierdo:"))
       n3=int(input("Ingresa el  nodo derecho:"))
       raiz=Nodo(n1,Nodo(n2),Nodo(n3))
       print("Recorrido Inorden:")
       recorrer_inorden(raiz)
       print()
        
    elif opcion=="13":

        print("total acumulado:",sumar_entradas())
    elif opcion=="14":
    
        pedir_clave()
    elif opcion =="15":
        fg=input("ingresa una palabra o un parrafo:")
        recursividad.append(fg)
        print("el resultado es:",eliminar_vocales(fg))

    elif opcion=="16":
        print("Has salido")
        break

    else:
        print("Valor incorrecto")