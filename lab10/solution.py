import numpy as np

def make_table(rows, columns):
    array = np.arange(0, rows * columns)
    return array.reshape(rows, columns).tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    matrix = np.asarray(matrix, dtype=float)
    return matrix[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    matrix = np.asarray(matrix, dtype=float)
    matrix_new = matrix.copy()
    matrix_new[row_start:row_stop, column_start:column_stop] = value
    return matrix_new.tolist()

def matrix_vector_product(matrix, vector):
    matrix = np.asarray(matrix, dtype=float)
    vector = np.asarray(vector, dtype=float)
    return (matrix @ vector).tolist()

def matrix_multiply(left, right):
    left = np.asarray(left, dtype=float)
    right = np.asarray(right, dtype=float)
    return (left @ right).tolist()

def transpose_matrix(matrix):
    matrix = np.asarray(matrix, dtype=float)
    return matrix.T.tolist()

def solve_system(matrix, vector):
    matrix = np.asarray(matrix, dtype=float)
    vector = np.asarray(vector, dtype=float)
    x = np.linalg.solve(matrix, vector)
    return x.round(6).tolist()

def tensor_channel_mean(tensor):
    tensor = np.asarray(tensor)
    return tensor.mean(axis=-1).tolist()

def point_distance(first, second):
    first = np.asarray(first, dtype=float)
    second = np.asarray(second, dtype=float)
    return np.linalg.norm(first - second)