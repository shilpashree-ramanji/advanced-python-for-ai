
def validate_document(document):

    if "name" not in document:
        raise KeyError("Document name is missing")

    if "pages" not in document:
        raise KeyError("Page count is missing")

    pages = document["pages"]

    if not isinstance(pages, int):
        raise TypeError("Page count must be an integer")

    if pages <= 0:
        raise ValueError("Page count must be positive")

    return True


documents = [
    {"name": "AI_Guide.pdf", "pages": 25},
    {"name": "Python_Guide.pdf", "pages": "invalid"},
    {"name": "ML_Guide.pdf", "pages": -10},
    {"name": "RAG_Guide.pdf"},
    {"name": "NLP_Guide.pdf", "pages": 40}
]


for document in documents:

    try:
        validate_document(document)

    except KeyError as error:
        print("MISSING DATA:", error)

    except TypeError as error:
        print("TYPE ERROR:", error)

    except ValueError as error:
        print("INVALID VALUE:", error)

    else:
        print("VALID DOCUMENT:", document["name"])
