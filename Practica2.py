'''
    Realizar un programa que nos permita realizar las operacione básicas}
    +, -, *, / utilizando funciones para cada operacion y pedir los datos
    parametros, lo primero que se visualiza sera el menu

    1.- Suma,
    2.- Resta,
    3.- Multiplicar
    4.- Dividir
    5.- Salir
    Opcion: Luego de salir la operacion se debe de mostrar y regresar al menu
'''
import os

def funcionSuma(num1,num2):
    suma=num1+num2
    print("El resultado de la suma es: ", suma)

def funcionResta(num1, num2):
    resta=num1-num2
    print("El resultado de la resta es: ", resta)

def funcionMultipicar(num1,num2):
    multiplicar=num1*num2
    print("El resultado de la multiplicacion es: ", multiplicar)

def funcionDividir(num1,num2):
    dividir=num1/num2
    print("El resultado de la division es: ", dividir)

def funcionSalir():
    os.system("cls")

def funcionMenu():
    print("")
    print("Calculadora")
    print("1.- Suma")
    print("2.- Resta")  
    print("3.- Multiplicacion")
    print("4.- Dividir")
    print("5.- Salir")
    opcion=int(input("Ingresa la operacion a realizar: "))
    if(opcion==5):
        funcionSalir()
        funcionMenu()
    else:
        num1=int(input("Ingresa el primer numero: "))
        num2=int(input("Ingresa el segundo numero: "))

        if opcion==1:
            funcionSuma(num1,num2)
            funcionMenu()
        elif opcion==2:
            funcionResta(num1,num2)
            funcionMenu()
        elif opcion==3:
            funcionMultipicar(num1,num2)
            funcionMenu()
        elif opcion==4:
            funcionDividir(num1,num2)
            funcionMenu()
        else:
            print("Opcion no valida")
            funcionMenu()

if __name__ == "__main__":
    funcionMenu()