import numpy as np

def make_hours():
    return np.arange(0, 22, 3)

def vector_report(values):
    return {
        "third" : values[2],
        "last" : values[-1], 
        "middle" : values[2:6].tolist(),
        "every_second" : values[::2].tolist(),
        "reserved" : values[::-1].tolist()
    }

def change_vector(values):
    vector = values.copy()
    vector[2:5] = [99.0]
    vector[::2] = [-1]
    return vector

def cap_above(values, limit):
    val_new = values.copy()
    val_new[val_new > limit] = limit
    return val_new

def celsius_to_fahrenheit(values):
    val_new = values.copy()
    return val_new * 9 / 5 + 32

# values = make_hours()
# print(arr)
# print(vector_report(arr))
# print(change_vector(arr))
# print(cap_above(arr, 7.0))
# print(celsius_to_fahrenheit(arr))

# arr_new = change_vector(arr)
# print(arr)
# print(arr_new)