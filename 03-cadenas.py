texto='desarrollo web profesional utl'

print(texto)
print(texto.lower())
#Minusculas
print(texto.upper())
#Mayusculas
print(texto.title())
#Title primera letra en mayuscula
print(texto.find("al"))
#Posicion donde encontro la cadna al
print(texto.count("e"))

print(texto.replace("e", "a"))

cadenaSeparada=texto.split(" ")
print(cadenaSeparada)
#Lista separadaa por el espacio

print(type(cadenaSeparada))
#Saber el tipo de dato de la variable

print(cadenaSeparada[3])
#Imprimir posicion de la lista