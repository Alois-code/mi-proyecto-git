def calc(tipo, a, b=0):
    if tipo == "cuadrado":
        if a <= 0:
            print("Dato invalido")
            return 0
        res = a * a
        print("Area:", res)
        return res
    elif tipo == "rectangulo":
        if a <= 0 or b <= 0:
            print("Dato invalido")
            return 0
        res = a * b
        print("Area:", res)
        return res

calc("cuadrado", 4)
calc("rectangulo", 5, 3)