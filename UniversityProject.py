import numpy as np
import math


def calculate_double_integral(a, b, c, d, n, m):

    hx = (b - a) / n
    hy = (d - c) / m

    def f(x, y):
        return math.exp(-(x**2 + y**2))

    def get_weight(i, j):
        if (i == 0 or i == n) and (j == 0 or j == m):
            return 1
        elif i == 0 or i == n or j == 0 or j == m:
            return 2
        else:
            return 4

    integral = 0
    for i in range(n + 1):
        for j in range(m + 1):
            x = a + i * hx
            y = c + j * hy
            weight = get_weight(i, j)
            integral += weight * f(x, y)

    integral = (hx * hy / 4) * integral

    return integral


if __name__ == "__main__":

    a, b = 0, 1
    c, d = 0, 1
    n, m = 10, 10

    result = calculate_double_integral(a, b, c, d, n, m)
    print(f"natije entegral dovgane: {result}")
