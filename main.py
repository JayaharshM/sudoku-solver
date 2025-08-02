import numpy as np

list = [
    [7, 8, 0, 4, 0, 0, 1, 2, 0],
    [6, 0, 0, 0, 7, 5, 0, 0, 9],
    [0, 0, 0, 6, 0, 1, 0, 7, 8],
    [0, 0, 7, 0, 4, 0, 2, 6, 0],
    [0, 0, 1, 0, 5, 0, 9, 3, 0],
    [9, 0, 4, 0, 6, 0, 0, 0, 5],
    [0, 7, 0, 3, 0, 0, 0, 1, 2],
    [1, 2, 0, 0, 0, 7, 4, 0, 0],
    [0, 4, 9, 2, 0, 6, 0, 0, 7]
]
new_list = []


def possible(x, y, n):

    for i in range(9):
        if list[i][x] == n or list[y][i] == n:
            return False
    x1 = (x // 3) * 3
    y1 = (y // 3) * 3
    for y in range(3):
        for x in range(3):
            if list[y1 + y][x1 + x] == n:
                return False
    return True


def solver():
    for y in range(9):
        for x in range(9):
            if list[y][x] == 0:
                for n in range(1, 10):
                    if possible(x, y, n):
                        list[y][x] = n
                        solver()
                        list[y][x] = 0
                return
    print(np.matrix(list))


solver()