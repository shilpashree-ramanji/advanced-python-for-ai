import sys
import tracemalloc

small_list = [1, 2, 3]
large_list = list(range(10000))

print("Small list size:", sys.getsizeof(small_list))
print("Large list size:", sys.getsizeof(large_list))
print("Integer size:", sys.getsizeof(100))
print("String size:", sys.getsizeof("Python"))

tracemalloc.start()

documents = [
    {"id": i, "content": f"This is document number {i}"}
    for i in range(10000)
]

current, peak = tracemalloc.get_traced_memory()

print(f"Current memory: {current / 1024:.2f} KB")
print(f"Peak memory: {peak / 1024:.2f} KB")

tracemalloc.stop()