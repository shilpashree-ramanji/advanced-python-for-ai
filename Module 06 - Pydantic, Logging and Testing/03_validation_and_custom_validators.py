from pydantic import BaseModel, Field, field_validator

class DocumentUpload(BaseModel):

    document_id: int = Field(gt=0)
    document_name: str = Field(min_length=1)
    file_type: str
    file_size_mb: float = Field(gt=0, le=20)

    @field_validator("file_type", mode="before")
    @classmethod
    def normalize_file_type(cls, value):

        if isinstance(value, str):
            return value.lower().strip()

        return value

    @field_validator("file_type")
    @classmethod
    def validate_file_type(cls, value):

        allowed_types = ["pdf", "docx", "txt"]

        if value not in allowed_types:
            raise ValueError("Unsupported file type")

        return value


document = DocumentUpload(
    document_id=101,
    document_name="Healthcare Knowledge",
    file_type=" PDF ",
    file_size_mb=5.5
)

print(document)