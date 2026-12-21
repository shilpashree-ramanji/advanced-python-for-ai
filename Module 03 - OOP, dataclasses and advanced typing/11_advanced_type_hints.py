
from typing import Callable, Literal, Optional, Protocol, TypedDict


# 1. Literal
DocumentStatus = Literal["PENDING", "PROCESSING", "COMPLETED"]


# 2. TypedDict
class DocumentMetadata(TypedDict):
    doc_id: int
    name: str
    status: DocumentStatus


# 3. Protocol
class EmbeddingProvider(Protocol):

    def generate_embedding(self, text: str) -> list[float]:
        ...


# 4. Implementations
class OpenAIEmbedding:

    def generate_embedding(self, text: str) -> list[float]:
        print("Generating embedding using OpenAI")
        return [0.12, 0.45, 0.78]


class HuggingFaceEmbedding:

    def generate_embedding(self, text: str) -> list[float]:
        print("Generating embedding using Hugging Face")
        return [0.21, 0.56, 0.89]


# 5. Main processing function
def process_document(
    metadata: DocumentMetadata,
    provider: EmbeddingProvider,
    description: Optional[str] = None,
    processor: Optional[Callable[[str], str]] = None
) -> list[float]:

    print("\nProcessing:", metadata["name"])
    print("Status:", metadata["status"])

    if description is not None:
        print("Description:", description)

    text = metadata["name"]

    if processor is not None:
        text = processor(text)

    embedding = provider.generate_embedding(text)

    print("Embedding:", embedding)

    return embedding


# 6. Text processor
def clean_text(text: str) -> str:
    return text.strip().lower()


# 7. Create metadata
document: DocumentMetadata = {
    "doc_id": 101,
    "name": "AI_Guide.pdf",
    "status": "PROCESSING"
}


# 8. Execute with OpenAI
openai = OpenAIEmbedding()

process_document(
    metadata=document,
    provider=openai,
    description="AI Engineering learning document",
    processor=clean_text
)


# 9. Execute with Hugging Face
huggingface = HuggingFaceEmbedding()

process_document(
    metadata=document,
    provider=huggingface
)
