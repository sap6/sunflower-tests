import math


def fibonacci(rank):
    try:
        rank = int(rank)
        a, b = 0, 1
        for _ in range(rank):
            a, b = b, a + b
        return a
    except:
        try:
            rank = float(rank)
            sqrt5 = math.sqrt(5)
            phi = (1 + sqrt5) / 2
            return (phi**rank - math.cos(math.pi * rank) * phi ** (-rank)) / sqrt5
        except ValueError:
            pass
    finally:
        TypeError("Rank must be a number!")
