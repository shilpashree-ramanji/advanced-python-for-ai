from pydantic import BaseModel

class DocumentMetadata(BaseModel):
    author: str
    source: str
    pages: int


class Document(BaseModel):
    document_id: int
    document_name: str
    metadata: DocumentMetadata


document = Document(
    document_id=101,
    document_name="RAG Architecture",
    metadata={
        "author": "John",
        "source": "Healthcare Knowledge Base",
        "pages": 25
    }
)

print(document)
print(document.metadata.author)
print(document.metadata.pages)