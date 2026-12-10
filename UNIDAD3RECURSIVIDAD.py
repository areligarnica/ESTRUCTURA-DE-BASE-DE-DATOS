#RECURSIVIDAD
def cuenta_regresiva(n):
    if n <=0:
        print("Inicio")
    else:
        print(n)
        cuenta_regresiva(n-1)

cuenta_regresiva(2)

def sumar(numeros):
    if len (numeros) == 0:
        return 0
    return numeros[0] + sumar(numeros[1:])

print(sumar([5,4,8]))

def factorial(X):
    if X== 0 or X ==1:
        return 1
    return X *factorial(X-1)
print(factorial(3))
                                                      
def palidromo(texto):
    texto = texto.lower().replace(" ","")               
    if len (texto)<=1:
        return True
    if texto[0] !=texto[-1]:
        return False
    return palidromo(texto[1:-1])

print(palidromo("somos"))   


def  invertir(texto1):
    if len (texto1)<= 1:
        return texto1
    return invertir (texto1[1:]) + texto1
print(invertir("Python"))
    

def potencia(base,exponente):
    if exponente == 0:
        return 1
    return base* potencia(base,exponente-1)
print(potencia(5,5))




