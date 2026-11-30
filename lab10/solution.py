import numpy as np

ROUND_DIGITS = 6
CHANNEL_AXIS = -1


def _as_matrix(matrix):
    return np.asarray(matrix, dtype=float)


def make_table(rows, columns):
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    block = _as_matrix(matrix)[row_start:row_stop, column_start:column_stop]
    return block.tolist()


def replace_rectangle(matrix, row_start, row_stop,
                      column_start, column_stop, value):
    result = _as_matrix(matrix).copy()
    result[row_start:row_stop, column_start:column_stop] = value
    return result.tolist()
