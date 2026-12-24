# Module 06 — Pydantic, Logging and Testing
## Advanced Python for AI Engineering — Study Guide

This guide consolidates the 11 lessons in Module 06 and their practical AI engineering patterns.

## 1. Pydantic Fundamentals

Python type hints describe expected types but do not ordinarily validate values at runtime. Pydantic models parse and validate data using type annotations.

```python
from pydantic import BaseModel

class EmbeddingRequest(BaseModel):
    document_id: int
    text: str
    model: str

request = EmbeddingRequest(
    document_id="101",
    text="What is machine learning?",
    model="embedding-model",
)
print(request.document_id)       # 101
print(type(request.document_id)) # int
```

Compatible values may be coerced; invalid values raise `ValidationError`. Use models at application boundaries such as API requests, document ingestion, and AI service inputs.

## 2. Pydantic Models and Fields

```python
from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    request_id: int
    user_prompt: str = Field(min_length=10, max_length=2000)
    model_name: str
    temperature: float = Field(default=0.7, ge=0, le=2)
    max_tokens: int = Field(default=500, gt=0)
    conversation_id: str | None = None
```

`description: str | None` accepts a string or `None` but is still required. `description: str | None = None` is not required. `Field()` supports constraints such as `min_length`, `max_length`, `gt`, `ge`, `lt`, and `le`. Aliases map external field names to model fields.

## 3. Validation and Custom Validators

Use `@field_validator` for field-specific rules and `@model_validator` for rules involving multiple fields.

```python
from pydantic import BaseModel, field_validator

class EmbeddingRequest(BaseModel):
    model_name: str

    @field_validator("model_name", mode="before")
    @classmethod
    def normalize(cls, value):
        return value.strip().lower()

    @field_validator("model_name")
    @classmethod
    def supported_model(cls, value):
        if value not in {"embedding-small", "embedding-large"}:
            raise ValueError("Unsupported embedding model")
        return value
```

`mode="before"` runs on raw input before normal parsing; the default after mode runs after parsing. Validators should return the validated value. Raise `ValueError` for invalid values. Use model validators for cross-field business rules.

## 4. Serialization and Deserialization

Serialization converts a model to a dictionary or JSON. Deserialization parses data into a validated model.

```python
from pydantic import BaseModel

class EmbeddingResponse(BaseModel):
    document_id: int
    model_name: str
    embedding: list[float]
    token_count: int

response = EmbeddingResponse(
    document_id=101,
    model_name="embedding-small",
    embedding=[0.12, 0.45, 0.78],
    token_count=12,
)

data = response.model_dump()
json_text = response.model_dump_json()
restored = EmbeddingResponse.model_validate(data)
restored_json = EmbeddingResponse.model_validate_json(json_text)
```

Useful options include `exclude`, `exclude_none`, `exclude_unset`, `exclude_defaults`, and `by_alias=True`.

## 5. Nested Models and Data Structures

```python
from pydantic import BaseModel, Field

class EmbeddingConfig(BaseModel):
    model_name: str
    dimensions: int = Field(gt=0)
    normalize: bool = True

class DocumentChunk(BaseModel):
    chunk_id: int
    text: str
    embedding: list[float]

class Document(BaseModel):
    document_id: int
    document_name: str
    config: EmbeddingConfig
    chunks: list[DocumentChunk]
    tags: list[str]

document = Document(
    document_id=101,
    document_name="RAG Architecture",
    config={"model_name": "embedding-small", "dimensions": 3},
    chunks=[{
        "chunk_id": 1,
        "text": "Introduction to RAG",
        "embedding": [0.1, 0.2, 0.3],
    }],
    tags=["AI", "RAG"],
)
```

When a nested model field receives a dictionary, Pydantic validates it and creates the nested model instance. Other useful types include `list[str]`, `dict[str, int]`, `tuple`, `set`, `str | None`, and unions.

## 6. Settings and Environment Variables

Install `pydantic-settings`:

```bash
python -m pip install pydantic-settings
```

```python
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "AI Assistant"
    model_name: str = "default-model"
    api_timeout: int = 30
    openai_api_key: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

settings = Settings()
```

Example `.env`:

```text
APP_NAME=AI Assistant
MODEL_NAME=default-model
API_TIMEOUT=60
OPENAI_API_KEY=replace-with-a-local-secret
```

Never hardcode or commit secrets. Add `.env` to `.gitignore`; commit an `.env.example` with placeholders only. Use environment variables for deployment configuration and a managed secret store such as Azure Key Vault for production secrets. Do not print secrets. A relative `.env` path is resolved from the process working directory.

## 7. Logging Fundamentals

Logging records events with severity and context.

```python
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

handler = logging.StreamHandler()
formatter = logging.Formatter(
    "%(asctime)s | %(name)s | %(levelname)s | %(message)s"
)
handler.setFormatter(formatter)
logger.addHandler(handler)

logger.info("Application started")
logger.warning("Document metadata is missing")
logger.error("Retrieval failed")
```

Levels, from least to most severe: `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`.

Prefer parameterized messages: `logger.info("Processing document_id=%s", document_id)`. Inside an exception handler, `logger.exception()` includes the traceback. Avoid logging API keys, tokens, or sensitive user data.

## 8. Unit Testing with pytest

Unit tests check components independently.

```python
def split_text(text: str, chunk_size: int) -> list[str]:
    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")
    return [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
    ]
```

```python
import pytest
from chunking import split_text

def test_split_text():
    assert split_text("ABCDEFGHIJ", 4) == ["ABCD", "EFGH", "IJ"]

def test_invalid_chunk_size():
    with pytest.raises(ValueError):
        split_text("ABCDEFGHIJ", 0)
```

Run tests with `python -m pytest -v`. Pytest discovers `test_*.py` / `*_test.py` files and `test_*` functions. Use `assert` for expected outcomes and `pytest.raises()` for expected exceptions.

## 9. Fixtures and Parameterized Tests

Fixtures provide reusable test data or setup.

```python
import pytest

@pytest.fixture
def sample_document():
    return {
        "document_id": 101,
        "text": "Python is useful for AI engineering",
        "source_type": "PDF",
    }

def test_document_id(sample_document):
    assert sample_document["document_id"] == 101
```

Pytest injects a fixture into tests that request it by name. Scopes are `function` (default), `class`, `module`, and `session`. Broader scopes reuse the fixture longer; take care with shared mutable state.

Parameterization runs one test against multiple cases:

```python
import pytest

@pytest.mark.parametrize(
    "text, expected",
    [
        ("Python is powerful", 3),
        ("Generative AI", 2),
        ("", 0),
    ],
)
def test_token_count(text, expected):
    assert len(text.split()) == expected
```

Fixtures reduce repeated setup; parameterization reduces repeated test logic.

## 10. Mocking and Testing API Calls

Mocking replaces a real dependency with a controlled substitute. It avoids real network calls, API costs, credentials, slow tests, and nondeterministic responses.

```python
from unittest.mock import Mock

def generate_answer(prompt: str, llm_client):
    if not prompt.strip():
        raise ValueError("Prompt cannot be empty")
    return llm_client.generate(prompt)

def test_generate_answer():
    mock_client = Mock()
    mock_client.generate.return_value = "A mocked answer"

    result = generate_answer("Explain RAG", mock_client)

    assert result == "A mocked answer"
    mock_client.generate.assert_called_once_with("Explain RAG")
```

`Mock()` creates a mock. `return_value` defines the return value. `side_effect` can raise an exception or define custom behavior. `patch()` temporarily replaces a dependency at the name lookup location used by the code under test. `AsyncMock` is for async dependencies; async tests can use `pytest-asyncio` and `@pytest.mark.asyncio`.

Mock LLM, embedding, vector database, and external HTTP services in unit tests. Use real provider calls only in controlled integration tests.

## 11. Code Quality and Production Patterns

Production-oriented code should be readable, maintainable, testable, reliable, secure, and configurable.

### Separation of concerns

```text
rag_application/
├── app/
│   ├── config.py
│   ├── document_processor.py
│   ├── embedding_service.py
│   ├── retriever.py
│   ├── llm_service.py
│   └── main.py
├── tests/
├── .env.example
├── .gitignore
└── requirements.txt
```

Keep each module focused on a responsibility.

### Dependency injection

Pass dependencies into a class instead of constructing concrete clients inside it:

```python
class EmbeddingService:
    def __init__(self, client):
        self.client = client

    def generate(self, text: str):
        return self.client.embed(text)
```

This makes it easier to substitute a mock client in tests or another provider in a different environment.

Use clear type hints, but remember that type hints alone do not enforce runtime validation. Avoid silently swallowing exceptions: log useful context and handle or re-raise errors deliberately. Keep dependencies documented and use controlled, tested versions for reproducible deployments.

### Production readiness checklist

- [ ] Clear module and folder structure
- [ ] Meaningful names and consistent type hints
- [ ] Runtime validation at application boundaries
- [ ] Configuration separated from source code
- [ ] Secrets excluded from Git
- [ ] Useful logs without sensitive data
- [ ] Intentional exception handling
- [ ] Unit tests for success and failure cases
- [ ] External services mocked in unit tests
- [ ] Dependencies documented and controlled
- [ ] `.venv/` and `.env` excluded from Git

## Final Review

Be ready to explain and demonstrate:
1. Pydantic parsing and validation.
2. Required, nullable, and optional fields.
3. Field validators versus model validators.
4. Serialization and deserialization.
5. Nested models and typed collections.
6. Environment variables, `.env`, Pydantic Settings, and secret management.
7. Logging levels, handlers, formatters, and tracebacks.
8. Unit tests, assertions, and exception tests.
9. Fixtures, scopes, and parameterized tests.
10. Mock, AsyncMock, patch, return values, and side effects.
11. Separation of concerns, dependency injection, and production code quality.

## Suggested Integration Practice

Build a small document-processing component that accepts a validated Pydantic request, loads settings through Pydantic Settings, validates and splits document text, logs processing events, handles invalid input, has pytest coverage for success and failure cases, and uses mocks for external dependencies. This brings together the core ideas from all 11 lessons.
