import numpy as np


def reshape_rows(values, width):
    if width <= 0 or len(values) % width != 0:
        return []

    matrix = np.asarray(values, dtype=float).reshape(-1, width)
    return matrix.round(6).tolist()


def block(matrix, rows, columns):
    if not matrix or not rows or not columns:
        return []

    array = np.asarray(matrix, dtype=float)
    selected = array[np.ix_(rows, columns)]
    return selected.round(6).tolist()


def column_means(matrix):
    if not matrix:
        return []

    array = np.asarray(matrix, dtype=float)
    if array.size == 0:
        return []

    means = np.mean(array, axis=0)
    return means.round(6).tolist()


def column_range(matrix, column):
    if not matrix:
        return 0.0

    array = np.asarray(matrix, dtype=float)
    if array.size == 0:
        return 0.0

    values = array[:, column]
    span = values.max() - values.min()
    return round(float(span), 6)
