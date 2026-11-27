import math


def es_primo(numero: int) -> bool:
    if numero < 2:
        return False

    limite_divisores = math.isqrt(numero) + 1
    for divisor in range(2, limite_divisores):
        if numero % divisor == 0:
            return False

    return True