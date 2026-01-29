#!/usr/env/python

import numpy as np
from math import pi

smoothing = 2

def kernel(dist: float):
    q = np.linalg.norm(dist) / smoothing
    norm = 5 / (15 * np.pi * smoothing ** 2)
    if q >= 2:
        return 0
    elif q > 1:
        return (2 - q) ** 3 * norm
    else:
        return ((2 - q) ** 3 + 4 * (1 - q) ** 3) * norm


def gradient(dist: np.ndarray):
    q = np.linalg.norm(dist) / smoothing
    norm = dist / (6 * smoothing ** 2 * np.linalg.norm(dist))
    if q >= 2:
        return np.array([0,0])
    elif q > 1:
        return norm * (-3 * (2 - q) ** 2)
    else:
        return norm * (-3 * (2 - q) ** 2 + 12 * (1 - q) ** 2)


if __name__ == "__main__":
    center = np.array([3.5, 2.8])
    for y in range(1,3):
        for x in range(1, 7):
            xy = np.array([x, y])
            d = np.linalg.norm(center - xy)
            k = kernel(d) / kernel(0)
            grad = gradient(center - xy)
            print(x, y, d, k, grad[0], grad[1], sep='\t')
