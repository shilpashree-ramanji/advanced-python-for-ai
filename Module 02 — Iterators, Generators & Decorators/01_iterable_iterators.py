documents = ["invoice.pdf", "report.pdf", "contract.pdf"]

# Create an iterator
document_iterator = iter(documents)

# Retrieve the first document
print("First:", next(document_iterator))

# Retrieve the second document
print("Second:", next(document_iterator))

# Check the remaining items using a for loop
print("Remaining documents:")

for document in document_iterator:
    print(document)