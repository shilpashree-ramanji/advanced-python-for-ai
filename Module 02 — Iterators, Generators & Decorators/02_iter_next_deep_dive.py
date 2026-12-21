# Example 1: Creating an iterator
documents = ["invoice.pdf", "report.pdf", "contract.pdf"]

document_iterator = iter(documents)

print("Iterator type:", type(document_iterator))


# Example 2: Retrieving items manually
print("First:", next(document_iterator))
print("Second:", next(document_iterator))


# Example 3: Using a default value
print("Third:", next(document_iterator, "No document found"))

print("Fourth:", next(document_iterator, "No document found"))