import gc

class Node:
    def __init__(self, name):
        self.name = name
        self.reference = None

# Create two objects
first = Node("A")
second = Node("B")

# Create circular references
first.reference = second
second.reference = first

print("A references:", first.reference.name)
print("B references:", second.reference.name)

# Remove external references
del first
del second

# Request garbage collection
collected = gc.collect()

print("Objects collected:", collected)