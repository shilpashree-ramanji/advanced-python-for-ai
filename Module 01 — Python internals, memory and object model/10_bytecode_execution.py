import dis

def add_numbers(a, b):
    result = a + b
    return result

print(add_numbers(10, 20))

dis.dis(add_numbers)

code = add_numbers.__code__

print("Function name:", code.co_name)
print("Argument count:", code.co_argcount)
print("Local variables:", code.co_varnames)