#Crear lista de 200 notas

#En phyton debo usar librerias para facilitar mi trabajo 
import random

numeroAleatorio=random.randint(1,5)
print(f"ek numero generado fue: {numeroAleatorio}")

notas=[]
for i in range(5):    
    nota=random.randint(1,5)
    #Como agrego un elemento a una lista
    notas.append(nota)

#Probando losmetodos de las listas (list methods)
#notas.insert(0,45)
#notas.remove(2)
#notas.pop(0)
#print(notas)
#notas.sort(reverse=True)
#valor =notas.index(45)
#print(valor)

notas.clear()
print(notas)
