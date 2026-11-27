from abc import ABC, abstractmethod
import math


class FiguraGeometrica(ABC):
    @abstractmethod
    def calcular_area(self) -> float:
        pass

    @abstractmethod
    def nombre(self) -> str:
        pass


class Cuadrado(FiguraGeometrica):
    def __init__(self, lado: float):
        self.lado = lado

    def calcular_area(self) -> float:
        return self.lado ** 2

    def nombre(self) -> str:
        return "Cuadrado"


class Rectangulo(FiguraGeometrica):
    def __init__(self, base: float, altura: float):
        self.base = base
        self.altura = altura

    def calcular_area(self) -> float:
        return self.base * self.altura

    def nombre(self) -> str:
        return "Rectángulo"


class Circulo(FiguraGeometrica):
    def __init__(self, radio: float):
        self.radio = radio

    def calcular_area(self) -> float:
        return math.pi * (self.radio ** 2)

    def nombre(self) -> str:
        return "Círculo"


class ImpresoraAreas:
    def imprimir(self, figuras: list[FiguraGeometrica]) -> None:
        for figura in figuras:
            print(f"Área de {figura.nombre()}: {figura.calcular_area():.2f}")


if __name__ == "__main__":
    figuras = [
        Cuadrado(4),
        Rectangulo(5, 3),
        Circulo(2.5),
    ]
    ImpresoraAreas().imprimir(figuras)