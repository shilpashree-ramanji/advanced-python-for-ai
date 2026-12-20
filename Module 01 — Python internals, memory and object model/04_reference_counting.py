import sys

data = [10, 20, 30]

print("Initial Reference Count is : ", sys.getrefcount(data))

alias = data

print("After Creating a alias : ", sys.getrefcount(data))

another_alias = data

print("After creating another aliases : ", sys.getrefcount(data))

del alias

print("After deleting a one alias reference: ", sys.getrefcount(data))

del another_alias

print("After deleting another aliasing: ", sys.getrefcount(data))