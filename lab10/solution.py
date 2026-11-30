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
                          
def matrix_vector_product(matrix, vector) -> list[float]:
    return (_as_matrix(matrix) @ np.asarray(vector, dtype=float)).tolist()


def matrix_multiply(left, right) -> list[list[float]]:
    return (_as_matrix(left) @ _as_matrix(right)).tolist()


def transpose_matrix(matrix) -> list[list[float]]:
    return _as_matrix(matrix).T.tolist()


def solve_system(matrix, vector) -> list[float]:
    solution = np.linalg.solve(_as_matrix(matrix),
                               np.asarray(vector, dtype=float))
    return [round(float(x), ROUND_DIGITS) for x in solution]


def tensor_channel_mean(tensor) -> list:
    return np.mean(np.asarray(tensor, dtype=float),
                   axis=CHANNEL_AXIS).tolist()


def point_distance(first, second) -> float:
    delta = np.asarray(first, dtype=float) - np.asarray(second, dtype=float)
    return round(float(np.linalg.norm(delta)), ROUND_DIGITS)
