from pydantic import BaseModel

class EmbeddingRequest(BaseModel):
    document_id: int
    text: str
    model: str

request = EmbeddingRequest(
    document_id="101",
    text="What is machine learning?",
    model="text-embedding-model"
)

print(request)
print("Document ID:", request.document_id)
print("Type:", type(request.document_id))