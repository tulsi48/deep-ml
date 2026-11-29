import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    a = np.array(a)
    rows , cols = new_shape
    if a.size != rows * cols:
        return []
    a = a.flatten()
    reshaped_matrix = []
    for i in range(rows):
        reshaped_matrix.append(a[i*cols:(i+1)*cols].tolist())


    return reshaped_matrix