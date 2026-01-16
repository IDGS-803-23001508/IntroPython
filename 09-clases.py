class OperasBas:
    # declaracion de propiedades
    num1 = 0
    num2 = 0
    rest = 0

    # declaracion de constructor
    def __init__(self, x, y):
        self.num1 = x
        self.num2 = y

    # declaracion de metodos de clase
    def sumar(self):
        self.rest = self.num1 + self.num2
        print("La suma es: {}".format(self.rest))

    def restar(self):
        self.rest = self.num1 - self.num2
        print("La resta es: {}".format(self.rest))

def main():
    # crear objeto
    obj = OperasBas(4, 6)
    obj.sumar()
    obj.restar()

if __name__ == "__main__":
    main()

