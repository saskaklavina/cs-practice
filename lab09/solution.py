import numpy as np

HOURS_STEP = 3
HOURS_STOP = 22
REPLACE_WITH = 99
EVERY_SECOND = -1
TO_FAHRENHEIT = (9 / 5, 32)


def make_hours() -> list[int]:
    return np.arange(0, HOURS_STOP, HOURS_STEP).tolist()


def vector_report(values: list[float]) -> dict:
    arr = np.asarray(values, dtype=float)
    return {
        "third": float(arr[2]),
        "last": float(arr[-1]),
        "middle": arr[2:6].tolist(),
        "every_second": arr[::2].tolist(),
        "reversed": arr[::-1].tolist(),
    }


def change_vector(values: list[float]) -> list[float]:
    result = np.asarray(values, dtype=float).copy()
    result[2:5] = REPLACE_WITH
    result[1::2] = EVERY_SECOND
    return result.tolist()
