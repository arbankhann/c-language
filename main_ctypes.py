
import ctypes

# Load the C shared library
lib = ctypes.CDLL("./libmathops.so")

# Addition function
lib.add.argtypes = [ctypes.c_int, ctypes.c_int]
lib.add.restype = ctypes.c_int

# Multiplication function
lib.multipliy.argtypes = [ctypes.c_int, ctypes.c_int]
lib.multipliy.restype = ctypes.c_int

# Call C functions
sum_result = lib.add(10, 20)
multiply_result = lib.multipliy(5, 6)

print("sum =", sum_result)
print("multiply =", multiply_result)

