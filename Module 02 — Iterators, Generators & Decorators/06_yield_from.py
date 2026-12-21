def document_generator():
    yield "doc1.pdf"
    yield "doc2.pdf"
    yield "doc3.pdf"


def main_generator():
    print("Starting document processing")

    yield from document_generator()

    print("Document processing completed")


documents = main_generator()

for document in documents:
    print("Processing:", document)