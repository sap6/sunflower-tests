import math


def fibonacci(rank):
    rank = float(rank)
    sqrt5 = math.sqrt(5)
    phi = (1 + sqrt5) / 2
    return (phi**rank - math.cos(math.pi * rank) * phi ** (-rank)) / sqrt5
