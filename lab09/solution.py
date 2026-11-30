
import numpy as np

HOURS_STEP = 3
HOURS_STOP = 22

def make_hours() -> list[int]:
    return np.arange(0, HOURS_STOP, HOURS_STEP).tolist()
