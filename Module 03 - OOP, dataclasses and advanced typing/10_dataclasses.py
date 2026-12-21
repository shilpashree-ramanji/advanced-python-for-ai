
from dataclasses import dataclass, field


# ---------------------------------
# 1. Basic dataclass
# ---------------------------------

@dataclass
class Document:

    doc_id: int
    name: str
    file_type: str
    status: str = "PENDING"


# Create objects
doc1 = Document(101, "AI_Guide.pdf", "PDF")
doc2 = Document(102, "Python_Guide.docx", "DOCX")

print("1. BASIC DATACLASS")
print(doc1)
print(doc2)


# ---------------------------------
# 2. Compare dataclass objects
# ---------------------------------

print("\n2. OBJECT COMPARISON")

doc3 = Document(101, "AI_Guide.pdf", "PDF")

print(doc1 == doc3)


# ---------------------------------
# 3. Mutable default values
# ---------------------------------

@dataclass
class DocumentWithChunks:

    name: str
    chunks: list = field(default_factory=list)


print("\n3. MUTABLE DEFAULT VALUES")

document1 = DocumentWithChunks("AI_Guide.pdf")
document2 = DocumentWithChunks("Python_Guide.pdf")

document1.chunks.append("Introduction")
document1.chunks.append("Machine Learning")

print("Document 1 chunks:", document1.chunks)
print("Document 2 chunks:", document2.chunks)


# ---------------------------------
# 4. Frozen dataclass
# ---------------------------------

@dataclass(frozen=True)
class EmbeddingConfig:

    model_name: str
    dimension: int


print("\n4. FROZEN DATACLASS")

config = EmbeddingConfig("text-embedding-3-small", 1536)

print(config)

try:
    config.dimension = 3072
except AttributeError as error:
    print("Error:", error)


# ---------------------------------
# 5. Post initialization validation
# ---------------------------------

@dataclass
class VectorConfig:

    model_name: str
    dimension: int

    def __post_init__(self):

        if self.dimension <= 0:
            raise ValueError("Dimension must be positive")


print("\n5. POST INITIALIZATION")

vector = VectorConfig("embedding-model", 1536)

print(vector)

try:
    invalid_vector = VectorConfig("embedding-model", -100)
except ValueError as error:
    print("Validation error:", error)
