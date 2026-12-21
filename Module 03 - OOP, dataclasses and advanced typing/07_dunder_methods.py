
class Document:
    def __init__(self, name, chunks):
        self.name = name
        self.chunks = chunks

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Document(name='{self.name}', chunks={len(self.chunks)})"

    def __len__(self):
        return len(self.chunks)

    def __call__(self):
        print(f"Processing {self.name}")

    def __add__(self, other):
        combined_chunks = self.chunks + other.chunks
        return Document(
            name=f"{self.name} + {other.name}",
            chunks=combined_chunks
        )


# Create two document objects
doc1 = Document(
    "AI_Guide.pdf",
    ["Introduction", "Machine Learning", "Deep Learning"]
)

doc2 = Document(
    "Python_Guide.pdf",
    ["Python Basics", "OOP"]
)

# Test dunder methods
print("1. String representation:")
print(doc1)

print("\n2. Developer representation:")
print(repr(doc1))

print("\n3. Number of chunks:")
print(len(doc1))

print("\n4. Calling the object:")
doc1()

print("\n5. Adding two documents:")
combined_doc = doc1 + doc2
print(combined_doc)
print("Combined chunks:", len(combined_doc))
print("All chunks:", combined_doc.chunks)
