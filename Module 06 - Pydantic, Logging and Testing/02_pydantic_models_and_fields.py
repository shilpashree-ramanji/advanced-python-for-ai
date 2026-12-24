from pydantic import BaseModel

class Document(BaseModel):
    doc_id: int
    doc_name: str
    content: str
    source_tyoe: str
    pages: int

document = Document(
    doc_id = 101,
    doc_name = "RAG Architecture",
    content="Retrieval Augmented Generation...",
    source_tyoe="PDF",
    pages=25
)

print(document)
print(document.doc_name)
print(document.pages)