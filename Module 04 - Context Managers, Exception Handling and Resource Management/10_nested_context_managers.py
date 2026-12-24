from contextlib import contextmanager


@contextmanager
def document_session(document_name):

    print(f"Opening document session: {document_name}")

    try:
        yield document_name

    finally:
        print(f"Closing document session: {document_name}")


# Create source document
with open("source_document.txt", "w") as file:
    file.write(
        "Python is widely used in AI Engineering.\n"
        "RAG combines retrieval with generation.\n"
        "Embeddings represent text as vectors."
    )


# Process source and write output
with document_session("RAG Document"), \
     open("source_document.txt", "r") as source, \
     open("processed_document.txt", "w") as destination:

    content = source.read()

    print("\nReading source document...")

    processed_content = content.upper()

    destination.write(processed_content)

    print("Document processing completed.")


print("\nCheck processed_document.txt for output.")