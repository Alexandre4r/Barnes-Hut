class Tree:

    def __init__(self, b_array):
        self.b_array = b_array
        self.n = len(b_array)
        self.node = None
        x, y, L = find_root(b_array)
        self.x = x
        self.y = y
        self.L = L


def find_root(b_array):
    if len(b_array) <= 1:
        return None

    xmin, xmax, ymin, ymax = (b_array[0].x, b_array[0].x, b_array[0].y, b_array[0].y)

    for body in b_array:
        if body.x > xmax:
            xmax = body.x
        if body.x < xmin:
            xmin = body.x
        if body.y > ymax:
            ymax = body.y
        if body.y < ymin:
            ymin = body.y
    x = xmin
    y = ymin
    L = max(xmax - xmin, ymax - ymin)
    return xmin, ymin, L
