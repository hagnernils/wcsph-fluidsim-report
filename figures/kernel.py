import numpy as np
from math import pi

h = 2

def kernel(distance):
    sigma = 15 / (h**2 * 14 * pi)
    q = abs(distance) / h
    if distance <= 1:
        return (2-q)**3 - 4* (1-q)**3
    elif distance <= 2:
        return (2-q)**3
    return 0

