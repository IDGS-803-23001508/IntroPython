'''
Pedier al usuario que ingrese 20 numeros repetidos y sin repetir
los almacene en uan lista y luego los muestre la lista ordenada del menor al mayor, 
tambien nos diga cuantos son repetidos y cuantas veces se repitieron 
separalos entre paraleles e impares

[5,6,40, etc...]

5-2
2-3
3-3

pares: [2,8,4,6]
impares: [5,3,1,7,9]
'''
lista=[]

pares=[]
impares=[]

for i in range(20):
    num = int(input("Ingresa un numero: "))
    lista.append(num)

print(" ")
lista.sort()
print("Lista ordenada", lista)

for num in range(20):
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

#numeros repetidos
print(" ")
print("Numeros repetidos:")
repetidos = []
for numero in lista:
    if lista.count(numero) > 1 and numero not in repetidos:
        repetidos.append(numero)
        print("{} - {}".format(numero, lista.count(numero)))   



print(" ")
print("Pares:", pares)
print("Impares:", impares)
