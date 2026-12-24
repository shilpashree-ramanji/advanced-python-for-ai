from pydantic import BaseModel

class Document(BaseModel):
    document_id: int
    name: str
    pages: int

document = Document(
    document_id=101,
    name="RAG Architecture",
    pages=25
)

# Python dictionary
document_dict = document.model_dump()

print(document_dict)
print(type(document_dict))

# JSON string
document_json = document.model_dump_json()

print(document_json)
print(type(document_json))