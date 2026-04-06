def head_tilt(shape):
    x1, y1 = shape[0]
    x2, y2 = shape[16]

    if (x2 - x1) == 0:
        return 0

    slope = (y2 - y1) / (x2 - x1)
    return abs(slope)