"""
Pedir un numero al usuario
mostrar la tabla del multiplicar el numero
"""

num1 = int(input("Ingresa un numero: "))

for i in range(1,11):
    resultado=num1*i
    print("{} x {} = {}".format(num1,i,resultado))
