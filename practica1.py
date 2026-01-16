'''Operacion de multiplicacion de a x b utilizando sumas
    a=3
    b=4
    salida= 3+3+3+3=12
'''
a = 3
b = 4
x = 0
r = 0
txt = ""

while x < b:
    r += a
    x += 1
    txt += str(a)
    
    if x < b:
        txt += "+"
    else:
        txt += "=" + str(r)

print(txt)