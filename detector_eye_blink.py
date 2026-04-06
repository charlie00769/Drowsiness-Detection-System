import numpy as np

def compute(ptA, ptB):
    return np.linalg.norm(ptA - ptB)

def blinked(a, b, c, d, e, f):
    up = compute(b, d) + compute(c, e)
    down = compute(a, f)

    if down == 0:
        return 2

    ratio = up / (2.0 * down)

    if ratio > 0.25:
        return 2   # open
    elif ratio > 0.21:
        return 1   # drowsy
    else:
        return 0   # closed