import sys

class RegularDocument:
    def __init__(self, document_id, status):
        self.document_id = document_id
        self.status = status


document = RegularDocument("DOC-101", "RAW")

print(document.__dict__)

document.language = "English"

print(document.__dict__)

class SlottedDocument:
    __slots__ = ("document_id", "status")

    def __init__(self, document_id, status):
        self.document_id = document_id
        self.status = status


document = SlottedDocument("DOC-102", "RAW")

print(document.document_id)
print(document.status)

try:
    document.language = "English"
except AttributeError as error:
    print("Expected error:", error)

regular = RegularDocument("DOC-101", "RAW")
slotted = SlottedDocument("DOC-102", "RAW")

print("Regular instance:", sys.getsizeof(regular))
print("Regular dictionary:", sys.getsizeof(regular.__dict__))
print("Slotted instance:", sys.getsizeof(slotted))