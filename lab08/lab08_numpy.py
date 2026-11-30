import numpy as np

hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3, dtype=int)

print("Задание 1: hours и его метаданные")
print(f"  hours = {hours}")
print(f"  shape = {hours.shape}, ndim = {hours.ndim}, "f"size = {hours.size}, dtype = {hours.dtype}")
