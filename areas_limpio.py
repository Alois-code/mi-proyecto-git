def validar_positivos(*valores):
    if any(v <= 0 for v in valores):
        raise ValueError("Los valores deben ser mayores a cero.")


def area_cuadrado(lado):
    validar_positivos(lado)
    return lado * lado


def area_rectangulo(base, altura):
    validar_positivos(base, altura)
    return base * altura


def imprimir_area(figura, area):
    print(f"El área del {figura} es: {area}")


if __name__ == "__main__":
    imprimir_area("cuadrado", area_cuadrado(4))
    imprimir_area("rectángulo", area_rectangulo(5, 3))