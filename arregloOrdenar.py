#Ordenar
numeros1=[]   

for i in range (5):
    num= int(input("Ingresa un numero:"))
    numeros1.append(num)
print("la lista original:",numeros1)

numeros1.sort(reverse=True)#Se le pone reverse para ir de maYor a menor
print("la lista ordenada :",numeros1)

palabras1=["Juan","abel","yza","tomas"]
print("la lista original",palabras1)
palabras1.sort(reverse=True)
print("la lista ordenada:",palabras1)

