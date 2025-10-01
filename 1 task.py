import numpy as np
from numpy.linalg import det, inv, matrix_power


# 1 шаг
print ("Создаем numpy array")
my_array = np.arange(10, 70, 2)
print("Получившийся my_array:", my_array)

#2 шаг
A = my_array.reshape(6, 5)
A = A.T
print("Транспонированная матрица A:")
print(A)

# 3 шаг
A = A * 2.5
A[0] = A[0] - 5 # в одной строке
print("Матрица A - пребразованная")
print(A)

# 4 шаг
B = np.random.randint(0, 11, (6, 3))
print("Матрица B:")
print(B)

# 5 шаг
a = np.sum(A, 1)
b = np.sum(B, 0)
print("Вектор a:", a, "Размер вектора a:", a.shape)
print("Вектор b:", b, "Размер вектора b:", b.shape)

# 6 шаг
try:
    AB_multyply = np.dot(A, B)
    print("Умноженные матрицы:")
    print(AB_multyply)
except ValueError:
    print("Размеры матриц не позволяют их умножить")

# 7 шаг
A = np.delete(A, 2, axis = 1)
columns_for_B = np.random.randint(10, 21, (6, 3))
B = np.hstack(([B, columns_for_B]))
print("Матрица A:")
print(A)
print("ее размеры:", A.shape)
print("Матрица B:")
print(B)
print("ее размеры:", B.shape)

#8 шаг
det_A = det(A)
if abs(det_A) != 0:
    inv_A = inv(A)
    print("Определитель матрицы A:", det_A)
    print("Обратная к матрице A:")
    print(inv_A)
else:
    print("Определитель равен 0, невозможно найти обратную матрицу к A")

det_B = det(B)
if abs(det_B) != 0:
    inv_B = inv(B)
    print("Определитель матрицы B:", det_B)
    print("Обратная к матрице B:")
    print(inv_B)
else:
    print("Определитель равен 0, невозможно найти обратную матрицу к B")

# 9 шаг
A = matrix_power(A, 6)
print("Матрица A в степени 6:")
print(A)
B = matrix_power(B, 14)
print("Матрица B в степени 14:")
print(B)

# 10 шаг (3 вариант)
print("Решаем СЛУ из варианта 3")
coeffs = np.array([
    [3, -1.2, -8, 8],
    [21, -19, 0.5, 0],
    [7, 0, -4.9, -2],
    [1, -2, 13, 9]
])
right_col = np.array([20, -8, 11, 3])
answer = np.linalg.solve(coeffs, right_col)
f_x1 = answer[0]
print("x1 равен:", f_x1)
f_x2 = answer[1]
print("x2 равен:", f_x2)
f_x3 = answer[2]
print("x3 равен:", f_x3)
f_x4 = answer[3]
print("x4 равен:", f_x4)


