
from cffi import FFI

# Create a C foreign function interface
ffi = FFI()

# Declare the C function signatures
ffi.cdef("""
    int add(int a, int b);
    int multipliy(int a, int b);
""")

# Load the compiled C library
lib = ffi.dlopen("./libmathops.so")

# Call C functions
sum_result = lib.add(10, 20)
multipliy_result = lib.multipliy(5, 6)

print("Sum =", sum_result)
print("Multiplication =", multipliy_result)
