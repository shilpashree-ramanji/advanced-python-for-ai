
class DocumentError(Exception):
    pass


class InvalidDocumentError(DocumentError):
    pass


class UnsupportedFormatError(DocumentError):
    pass


class DocumentTooLargeError(DocumentError):
    pass


def validate_document(document):

    if "name" not in document:
        raise InvalidDocumentError("Document name is missing")

    if "size_mb" not in document:
        raise InvalidDocumentError("Document size is missing")

    if not isinstance(document["size_mb"], (int, float)):
        raise InvalidDocumentError("Document size must be numeric")

    if document["size_mb"] <= 0:
        raise InvalidDocumentError("Document size must be positive")

    if not document["name"].endswith((".pdf", ".txt")):
        raise UnsupportedFormatError("Unsupported document format")

    if document["size_mb"] > 50:
        raise DocumentTooLargeError("Maximum size allowed is 50 MB")

    return True


documents = [
    {"name": "AI_Guide.pdf", "size_mb": 10},
    {"name": "Python_Guide.docx", "size_mb": 5},
    {"name": "ML_Guide.pdf", "size_mb": 80},
    {"name": "RAG_Guide.txt", "size_mb": 15},
    {"name": "NLP_Guide.pdf", "size_mb": -5}
]


for document in documents:

    try:
        validate_document(document)

    except UnsupportedFormatError as error:
        print("FORMAT ERROR:", error)

    except DocumentTooLargeError as error:
        print("SIZE ERROR:", error)

    except InvalidDocumentError as error:
        print("VALIDATION ERROR:", error)

    except DocumentError as error:
        print("DOCUMENT ERROR:", error)

    else:
        print("VALID DOCUMENT:", document["name"])
