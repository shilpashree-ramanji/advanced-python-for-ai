def document_generator():
    print("Starting document processing")

    yield "doc1.pdf"

    print("Resuming document processing")

    yield "doc2.pdf"

    print("Resuming again")

    yield "doc3.pdf"

    print("All documents processed")


documents = document_generator()

print("Generator created")

print(next(documents))
print(next(documents))
print(next(documents))