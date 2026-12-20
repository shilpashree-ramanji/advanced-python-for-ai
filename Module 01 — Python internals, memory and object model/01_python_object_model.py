'''
A variable is simply a name that refers to an object in memory.

Every object has:
- Identity: Which object it is (id()).
- Type: What kind of object it is (type()).
- Value: What data it holds.
'''

#Example 1 — Object identity
doc_A = ['python', 'SQL', 'RAG']
doc_B = doc_A

print(doc_A)
print(doc_B)

print(doc_A is doc_B) #True

print(id(doc_A))
print(id(doc_B))

#Example 2 — Equality vs identity

doc_C = ['python', 'SQL', 'RAG']
print(doc_A is doc_C) # Flase, is checks whether they are the same object.
print(doc_A == doc_C) # True, == checks whether values are equal.

#Example 3 — Object type

print(type(doc_A))
print(type(doc_A[0]))
print(type(100))
print(type(10.5))
print(type({"name": "AI Engineer"}))