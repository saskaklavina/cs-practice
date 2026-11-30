import numpy as np

hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3, dtype=int)

print("Задание 1: hours и его метаданные")
print(f"  hours = {hours}")
print(f"  shape = {hours.shape}, ndim = {hours.ndim}, "f"size = {hours.size}, dtype = {hours.dtype}")

print("Задание 2: индексы и срезы в векторе hours")
print(f"  третий элемент        = {hours[2]}")
print(f"  последний элемент     = {hours[-1]}")
print(f"  индексы 2..5          = {hours[2:6]}")
print(f"  каждый второй         = {hours[::2]}")
print(f"  в обратном порядке    = {hours[::-1]}")
print()

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("Задание 3: строки и столбцы таблицы temperatures")
print(f"  shape            = {temperatures.shape}")
print(f"  ndim             = {temperatures.ndim}")
print(f"  size             = {temperatures.size}")
print(f"  [1, 2]           = {temperatures[1, 2]}")
print(f"  первая строка    = {temperatures[0]}")
print(f"  последний столбец= {temperatures[:, -1]}")
print(f"  первые 2 строки без 1-го столбца =\n{temperatures[:2, 1:]}")
center = temperatures[0:2, 1:3]          # строки 0,1 и столбцы 1,2
print(f"  центральный 2x2  =\n{center}")
print(f"  его shape        = {center.shape}")
print()

matrix = np.arange(1, 26).reshape(5, 5)

print("Задание 4: прямоугольные срезы matrix")
slices = {
    "первые 3 строки":            matrix[:3],
    "последние 2 строки":         matrix[-2:],
    "первые 2 столбца":           matrix[:, :2],
    "строки 1-3, столбцы 2-4":    matrix[1:4, 2:5],
    "правый нижний блок 2x2":     matrix[3:5, 3:5],
}
for name, part in slices.items():
    print(f"  {name} (shape={part.shape}):")
    print(f"{part}")
print()


print("Задание 5: изменение через срезы")
print(f"  changed_hours =\n{changed_hours}")
print(f"  исходный hours =\n{hours}  (не изменился благодаря .copy())")
print(f"  changed_matrix =\n{changed_matrix}")
print(f"  исходный matrix =\n{matrix}  (не изменился благодаря .copy())")
print()

numbers = np.arange(0, 12)
table = numbers.reshape(3, 4)
transposed = table.T

# reshape(3, 4) работает, потому что 3*4 == 12 == numbers.size.
# reshape(5, 3) упал бы: 5*3 == 15 != 12, элементы нельзя разложить без остатка.
print("Задание 6: изменение формы")
print(f"  numbers.shape    = {numbers.shape}")
print(f"  table.shape      = {table.shape}")
print(f"  transposed.shape = {transposed.shape}")
