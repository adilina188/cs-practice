import numpy as np

def make_hours():
    return np.arange(0, 22, 3).tolist()

def vector_report(values):
    values = np.asarray(values, dtype=float)

    return {
        "third" : values[2].item(),
        "last" : values[-1].item(), 
        "middle" : values[2:6].tolist(),
        "every_second" : values[::2].tolist(),
        "reserved" : values[::-1].tolist()
    }

def change_vector(values):
    values = np.asarray(values, dtype=float)
    vector = values.copy()

    vector[2:5] = 99
    vector[::2] = -1
    return vector.tolist()

def cap_above(values, limit):
    values = np.asarray(values, dtype=float)
    val_new = values.copy()
    val_new[val_new > limit] = limit
    return val_new.tolist()

def celsius_to_fahrenheit(values):
    values = np.asarray(values, dtype=float)
    val_new = values.copy()
    return (val_new * 9 / 5 + 32).tolist()

# arr = make_hours()
# print(arr)
# print(vector_report(arr))
# print(change_vector(arr))
# print(cap_above(arr, 7.0))
# print(celsius_to_fahrenheit(arr))

# arr_new = change_vector(arr)
# print(arr)
# print(arr_new)