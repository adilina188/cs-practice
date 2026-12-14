import numpy as np

def make_table(rows, columns):
    array = np.arange(0, rows * columns)
    return array.reshape(rows, columns)

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    return matrix[row_start:row_stop, column_start:column_stop]

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    matrix_new = matrix.copy()
    res = matrix_new[row_start:row_stop, column_start:column_stop] == value
    return res

def matrix_vector_product(matrix, vector):
    return matrix @ vector

def matrix_multiply(left, right):
    return left @ right

def transpose_matrix(matrix):
    return matrix.T 

def solve_system(matrix, vector):
    x = np.linalg.solve(matrix, vector)
    return round(x, 6)

def tensor_channel_mean(tensor):
    return tensor.mean(axis=-1)

def point_distance(first, second):
    return np.linaig.norm(first, second)
