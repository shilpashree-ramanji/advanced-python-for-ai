# Module 03 --- OOP, Dataclasses & Advanced Type Hints

Complete study notes for Python and AI Engineering. This module covers
11 concepts, runnable examples, practical applications, interview
questions and exercises.

## 1. Classes and Objects

A **class** is a blueprint; an **object** is an instance created from
it. Attributes hold data and methods define behaviour. `self` refers to
the current instance. `__init__` initialises an instance after creation;
technically, `__new__` creates it.

``` python
class Document:
    def __init__(self, doc_id, name):
        self.doc_id = doc_id
        self.name = name

    def display(self):
        return f"{self.doc_id}: {self.name}"

doc1 = Document(101, "AI_Guide.pdf")
doc2 = Document(102, "Python_Guide.pdf")
print(doc1.display())
print(doc2.display())
```

**AI use:** Represent each ingested file as a document object with an
ID, filename, text and processing status.

## 2. Instance Variables and Class Variables

Instance variables belong to one object. Class variables are defined in
the class body and shared through the class unless shadowed by an
instance attribute.

``` python
class EmbeddingModel:
    provider = "OpenAI"                 # class variable
    supported_dimensions = [768, 1536, 3072]

    def __init__(self, model_name, dimension):
        self.model_name = model_name    # instance variables
        self.dimension = dimension

model1 = EmbeddingModel("embedding-small", 1536)
model2 = EmbeddingModel("embedding-large", 3072)
print(model1.provider, model2.provider)
EmbeddingModel.provider = "Azure OpenAI"
print(model1.provider, model2.provider)
```

  Instance variable                 Class variable
  --------------------------------- ------------------------
  Belongs to an individual object   Belongs to the class
  Can differ between objects        Shared unless shadowed
  Usually assigned through `self`   Defined in class body

Avoid mutable class variables for per-instance state: one object's
mutation could affect all instances.

**AI use:** Store each model's name and dimension on its instance, and
shared defaults or supported model information at class level.

## 3. Encapsulation

Encapsulation groups data and behaviour and provides controlled ways to
interact with object state. Python uses naming conventions rather than
Java-style strict access modifiers.

-   `name`: public.
-   `_name`: internal-use convention; still accessible.
-   `__name`: triggers name mangling to reduce accidental name
    collisions; not security.

``` python
class EmbeddingConfiguration:
    def __init__(self, model_name, api_key):
        self.model_name = model_name
        self.__api_key = api_key

    def get_api_key(self):
        return self.__api_key

    def update_api_key(self, new_api_key):
        self.__api_key = new_api_key

config = EmbeddingConfiguration("embedding-small", "test-key")
print(config.get_api_key())
config.update_api_key("new-test-key")
```

Do not hard-code real secrets or print them in logs. Use a secure secret
manager or environment configuration.

## 4. Inheritance

Inheritance lets a child class reuse and specialise a parent class. It
models an **is-a** relationship.

``` python
class Document:
    def __init__(self, doc_id, name):
        self.doc_id = doc_id
        self.name = name

    def display_info(self):
        return f"{self.doc_id}: {self.name}"

    def extract_text(self):
        return "Extracting generic document text"

class PDFDocument(Document):
    def extract_text(self):
        return f"Extracting PDF: {self.name}"

class DOCXDocument(Document):
    def extract_text(self):
        return f"Extracting DOCX: {self.name}"

pdf = PDFDocument(101, "AI_Guide.pdf")
print(pdf.display_info())
print(pdf.extract_text())
```

Use `super()` to delegate to the next class in the method resolution
order, commonly to initialise parent state:

``` python
class PDFDocument(Document):
    def __init__(self, doc_id, name, page_count):
        super().__init__(doc_id, name)
        self.page_count = page_count
```

**AI use:** Specialised PDF, DOCX and HTML document classes can share
common document behaviour while implementing format-specific extraction.

## 5. Polymorphism

Polymorphism allows different objects to be used through a common
operation while each provides its own behaviour.

### Method overriding

``` python
class Document:
    def extract_text(self):
        return "Generic extraction"

class PDFDocument(Document):
    def extract_text(self):
        return "PDF extraction"

class DOCXDocument(Document):
    def extract_text(self):
        return "DOCX extraction"

for doc in [PDFDocument(), DOCXDocument()]:
    print(doc.extract_text())
```

### Duck typing

Duck typing focuses on whether an object provides the required
behaviour, not whether it inherits from a particular class.

``` python
class OpenAIEmbedding:
    def generate_embedding(self, text):
        return [0.1, 0.2, 0.3]

class HuggingFaceEmbedding:
    def generate_embedding(self, text):
        return [0.4, 0.5, 0.6]

def create_embedding(provider, text):
    return provider.generate_embedding(text)

print(create_embedding(OpenAIEmbedding(), "What is RAG?"))
print(create_embedding(HuggingFaceEmbedding(), "What is RAG?"))
```

**AI use:** A pipeline can call `generate_embedding()` on different
providers without knowing their internal implementation.

## 6. Composition

Composition builds a class using objects of other classes. It models a
**has-a** relationship. It is often a natural fit for AI pipelines.

``` python
class DocumentLoader:
    def load(self, path):
        print(f"Loading {path}")
        return "This is extracted document text."

class TextChunker:
    def chunk(self, text):
        print("Splitting text")
        return [text[:10], text[10:]]

class EmbeddingGenerator:
    def generate(self, chunks):
        print("Generating embeddings")
        return [[0.1, 0.2], [0.3, 0.4]]

class VectorStore:
    def save(self, embeddings):
        print(f"Saving {len(embeddings)} embeddings")

class RAGPipeline:
    def __init__(self, loader, chunker, embedder, vector_store):
        self.loader = loader
        self.chunker = chunker
        self.embedder = embedder
        self.vector_store = vector_store

    def run(self, path):
        text = self.loader.load(path)
        chunks = self.chunker.chunk(text)
        embeddings = self.embedder.generate(chunks)
        self.vector_store.save(embeddings)

pipeline = RAGPipeline(
    DocumentLoader(), TextChunker(),
    EmbeddingGenerator(), VectorStore()
)
pipeline.run("AI_Guide.pdf")
```

Passing dependencies into the constructor is a simple form of
**dependency injection**. It makes components easier to replace and
test.

  Inheritance                          Composition
  ------------------------------------ -------------------------------
  Is-a relationship                    Has-a relationship
  Child specialises parent             Object uses component objects
  Example: PDFDocument is a Document   RAGPipeline has a VectorStore

## 7. Dunder (Special) Methods

Dunder means double underscore. Special methods let custom objects work
with Python operations.

``` python
class Document:
    def __init__(self, name, chunks):
        self.name = name
        self.chunks = chunks

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Document(name={self.name!r}, chunks={len(self.chunks)})"

    def __len__(self):
        return len(self.chunks)

    def __call__(self):
        print(f"Processing {self.name}")

    def __add__(self, other):
        return Document(
            f"{self.name} + {other.name}",
            self.chunks + other.chunks
        )

doc1 = Document("AI_Guide.pdf", ["Intro", "ML", "DL"])
doc2 = Document("Python_Guide.pdf", ["Python", "OOP"])
print(doc1)                 # __str__
print(repr(doc1))           # __repr__
print(len(doc1))            # __len__
doc1()                      # __call__
combined = doc1 + doc2      # __add__
print(combined, len(combined), combined.chunks)
```

  Method          Operation                  Purpose
  --------------- -------------------------- --------------------------------------------
  `__init__`      Initialise instance        Set initial state
  `__str__`       `str(obj)`, `print(obj)`   User-friendly text
  `__repr__`      `repr(obj)`                Developer-oriented representation
  `__len__`       `len(obj)`                 Object length; return non-negative integer
  `__call__`      `obj()`                    Make instance callable
  `__add__`       `obj1 + obj2`              Define addition
  `__eq__`        `obj1 == obj2`             Define equality
  `__getitem__`   `obj[index]`               Define indexed access

`__str__` is intended for users; `__repr__` is intended for developers
and debugging. If `__str__` is absent, Python can fall back to
`__repr__`.

## 8. Properties (`@property`)

A property provides attribute-style access while allowing controlled
reading or assignment, such as validation.

``` python
class EmbeddingModel:
    def __init__(self, model_name, dimension):
        self.model_name = model_name
        self.dimension = dimension

    @property
    def dimension(self):
        return self._dimension

    @dimension.setter
    def dimension(self, value):
        if value <= 0:
            raise ValueError("Dimension must be positive")
        self._dimension = value

model = EmbeddingModel("embedding-model", 1536)
print(model.dimension)
model.dimension = 3072
print(model.dimension)
# model.dimension = -100  # raises ValueError
```

`@property` defines the getter; `@dimension.setter` defines the setter.
The backing attribute is `_dimension` to avoid recursively invoking the
property.

Example of a similarity threshold:

``` python
class RetrievalConfig:
    def __init__(self):
        self.similarity_threshold = 0.75

    @property
    def similarity_threshold(self):
        return self._similarity_threshold

    @similarity_threshold.setter
    def similarity_threshold(self, value):
        if not 0 <= value <= 1:
            raise ValueError("Threshold must be between 0 and 1")
        self._similarity_threshold = value

config = RetrievalConfig()
config.similarity_threshold = 0.85
print(config.similarity_threshold)
```

**AI use:** Validate positive chunk sizes and dimensions, similarity
thresholds between 0 and 1, and positive top-K values.

## 9. Instance, Class and Static Methods

### Instance method

Receives `self` and works with a particular object.

### Class method

Uses `@classmethod` and receives `cls`. It can access class state and is
often used for alternate constructors.

### Static method

Uses `@staticmethod`. It receives neither `self` nor `cls` automatically
and is useful for related utility logic.

``` python
class EmbeddingModel:
    provider = "OpenAI"

    def __init__(self, model_name, dimension):
        self.model_name = model_name
        self.dimension = dimension

    def display_model(self):                    # instance method
        return f"{self.model_name}: {self.dimension}"

    @classmethod
    def change_provider(cls, new_provider):     # class method
        cls.provider = new_provider

    @classmethod
    def create_default_model(cls):              # alternate constructor
        return cls("text-embedding-3-small", 1536)

    @staticmethod
    def validate_dimension(dimension):           # static method
        return dimension > 0

EmbeddingModel.change_provider("Azure OpenAI")
model = EmbeddingModel.create_default_model()
print(EmbeddingModel.provider)
print(model.display_model())
print(EmbeddingModel.validate_dimension(1536))
```

  -----------------------------------------------------------------------
  Feature           Instance method   Class method      Static method
  ----------------- ----------------- ----------------- -----------------
  Decorator         None              `@classmethod`    `@staticmethod`

  First parameter   `self`            `cls`             None
                                                        automatically

  Typical use       Object behaviour  Class state,      Utility logic
                                      alternate         
                                      constructor       
  -----------------------------------------------------------------------

## 10. Dataclasses

A dataclass is useful for classes primarily intended to store data.
`@dataclass` can generate methods such as `__init__`, `__repr__` and
`__eq__`.

### Basic dataclass

``` python
from dataclasses import dataclass

@dataclass
class Document:
    doc_id: int
    name: str
    file_type: str
    status: str = "PENDING"

doc1 = Document(101, "AI_Guide.pdf", "PDF")
print(doc1)
```

Type annotations describe expected types; dataclasses do not
automatically enforce them at runtime.

### Mutable defaults with `default_factory`

``` python
from dataclasses import dataclass, field

@dataclass
class DocumentWithChunks:
    name: str
    chunks: list[str] = field(default_factory=list)

doc1 = DocumentWithChunks("AI_Guide.pdf")
doc2 = DocumentWithChunks("Python_Guide.pdf")
doc1.chunks.append("Introduction")

print(doc1.chunks)
print(doc2.chunks)  # Independent empty list
```

`default_factory=list` creates a fresh list for every instance.

### Frozen dataclass

``` python
from dataclasses import dataclass

@dataclass(frozen=True)
class EmbeddingConfig:
    model_name: str
    dimension: int

config = EmbeddingConfig("embedding-small", 1536)
# config.dimension = 3072  # raises FrozenInstanceError
```

`frozen=True` prevents normal field reassignment; it does not deeply
freeze nested mutable objects.

### `__post_init__`

Runs after the generated constructor and can perform validation or
additional initialisation.

``` python
from dataclasses import dataclass

@dataclass
class VectorConfig:
    model_name: str
    dimension: int

    def __post_init__(self):
        if self.dimension <= 0:
            raise ValueError("Dimension must be positive")

config = VectorConfig("embedding-model", 1536)
```

**AI use:** Model document metadata, RAG settings, embedding
configuration, LLM settings and pipeline configuration.

## 11. Advanced Type Hints

Type hints document expected types and help editors and static type
checkers. Python does not generally enforce them at runtime.

### Optional

A value can be a type or `None`. `Optional[str]` is equivalent to
`str | None`.

``` python
def process_document(description: str | None = None) -> None:
    print(description)

process_document("AI learning document")
process_document()
```

`Optional` does not itself make a function argument omittable; a default
such as `= None` does that.

### Union

A value may be one of several types. `int | str` is the modern syntax;
`Union[int, str]` is the older equivalent.

``` python
def get_document_id(doc_id: int | str) -> str:
    return str(doc_id)

print(get_document_id(101))
print(get_document_id("DOC-101"))
```

### Literal

Restricts allowed values for static type checking.

``` python
from typing import Literal

DocumentStatus = Literal["PENDING", "PROCESSING", "COMPLETED"]

def update_status(status: DocumentStatus) -> None:
    print(status)

update_status("COMPLETED")
```

`Literal` alone does not validate values at runtime.

### Callable

Describes the expected signature of a function or callable object.

``` python
from collections.abc import Callable

def process_text(text: str, processor: Callable[[str], str]) -> str:
    return processor(text)

def clean_text(text: str) -> str:
    return text.strip().lower()

print(process_text("  HELLO AI  ", clean_text))
```

`Callable[[str], str]` means a callable accepting a string and returning
a string.

### TypedDict

Describes expected keys and value types in a dictionary. It is primarily
for static checking, not runtime validation.

``` python
from typing import TypedDict

class DocumentMetadata(TypedDict):
    doc_id: int
    name: str
    file_type: str
    status: str

metadata: DocumentMetadata = {
    "doc_id": 101,
    "name": "AI_Guide.pdf",
    "file_type": "PDF",
    "status": "COMPLETED"
}
print(metadata["name"])
```

### Protocol

A `Protocol` describes required behaviour. Structural typing means a
class can satisfy the protocol by implementing compatible members
without explicitly inheriting from it.

``` python
from typing import Protocol

class EmbeddingProvider(Protocol):
    def generate_embedding(self, text: str) -> list[float]:
        ...

class OpenAIEmbedding:
    def generate_embedding(self, text: str) -> list[float]:
        return [0.12, 0.45, 0.78]

class HuggingFaceEmbedding:
    def generate_embedding(self, text: str) -> list[float]:
        return [0.21, 0.56, 0.89]

def process_document(text: str, provider: EmbeddingProvider) -> list[float]:
    return provider.generate_embedding(text)

print(process_document("What is RAG?", OpenAIEmbedding()))
print(process_document("What is RAG?", HuggingFaceEmbedding()))
```

  Type hint                     Purpose
  ----------------------------- --------------------------------------
  `Optional[T]` / `T \| None`   T or None
  `Union[A, B]` / `A \| B`      Multiple possible types
  `Literal`                     Restrict to specified literal values
  `Callable`                    Describe callable signatures
  `TypedDict`                   Describe dictionary structure
  `Protocol`                    Describe required object behaviour

**AI use:** A RAG pipeline can accept any embedding provider that
satisfies the same protocol, making providers interchangeable.

## 12. Integrated Example --- Small Document Processing Pipeline

This combines dataclasses, composition, protocols, type hints and
interchangeable implementations. The embedding values below are
placeholders, not real model outputs.

``` python
from dataclasses import dataclass
from typing import Protocol

@dataclass
class Document:
    doc_id: int
    name: str
    text: str
    status: str = "PENDING"

class EmbeddingProvider(Protocol):
    def generate_embedding(self, text: str) -> list[float]:
        ...

class DemoEmbeddingProvider:
    def generate_embedding(self, text: str) -> list[float]:
        print(f"Creating demonstration embedding for: {text[:30]}")
        return [0.1, 0.2, 0.3]

class TextChunker:
    def __init__(self, chunk_size: int):
        self.chunk_size = chunk_size

    def split(self, text: str) -> list[str]:
        return [
            text[i:i + self.chunk_size]
            for i in range(0, len(text), self.chunk_size)
        ]

class DocumentProcessor:
    def __init__(self, chunker: TextChunker, provider: EmbeddingProvider):
        self.chunker = chunker
        self.provider = provider

    def process(self, document: Document) -> list[list[float]]:
        document.status = "PROCESSING"
        chunks = self.chunker.split(document.text)
        embeddings = [
            self.provider.generate_embedding(chunk)
            for chunk in chunks
        ]
        document.status = "COMPLETED"
        return embeddings

document = Document(
    101, "AI_Guide.pdf",
    "Retrieval augmented generation combines retrieval with language models."
)
processor = DocumentProcessor(TextChunker(20), DemoEmbeddingProvider())
embeddings = processor.process(document)

print(document)
print("Number of embeddings:", len(embeddings))
print("Status:", document.status)
```

A production version would call a real embedding model and handle API
errors, batching, rate limits and secure credentials.

## 13. Interview Revision Questions

1.  **Class vs object?** A class is a blueprint; an object is an
    instance.
2.  **What is `self`?** The conventional reference to the current
    instance.
3.  **`__new__` vs `__init__`?** `__new__` creates the instance;
    `__init__` initialises it.
4.  **Instance vs class variable?** Instance data belongs to one object;
    class data is shared through the class unless shadowed.
5.  **Does `__name` make an attribute private?** No. It triggers name
    mangling, not security.
6.  **What does `super()` do?** Delegates to the next class in the
    method resolution order.
7.  **What is polymorphism?** Different objects provide different
    behaviour through a common operation.
8.  **What is duck typing?** Compatibility is based on provided
    behaviour rather than inheritance.
9.  **What is composition?** Building an object from other objects; a
    has-a relationship.
10. **Inheritance vs composition?** Is-a vs has-a.
11. **What are dunder methods?** Special methods that define how objects
    work with Python operations.
12. **`__str__` vs `__repr__`?** User-friendly text vs
    developer-oriented representation.
13. **Why use `@property`?** Attribute-style access with controlled
    reading or assignment.
14. **Instance vs class vs static method?** `self`, `cls`, or no
    automatic first parameter.
15. **What is an alternate constructor?** A class method that creates an
    instance using an alternative path.
16. **What does `@dataclass` generate?** Common methods such as
    `__init__`, `__repr__` and `__eq__`.
17. **Why use `default_factory`?** To create a separate default mutable
    object for each instance.
18. **Is a frozen dataclass deeply immutable?** No; nested mutable
    objects may still be mutated.
19. **Do type hints validate at runtime?** Not by themselves.
20. **TypedDict vs dataclass?** TypedDict describes dictionary shape;
    dataclass creates instances with fields.
21. **What is Protocol?** A structural interface describing required
    object behaviour.

## 14. Practical Exercises

1.  Create a `Document` class with ID, name and file type.
2.  Add a class variable for the application's name.
3.  Create PDF and DOCX subclasses.
4.  Override `extract_text()` in both subclasses.
5.  Write one function that processes either document type.
6.  Build a RAG pipeline using composition and dependency injection.
7.  Add `__str__`, `__repr__` and `__len__` to a document class.
8.  Validate positive chunk size using a property.
9.  Add a class method that creates a default embedding configuration.
10. Create a dataclass for document metadata with a `default_factory`
    list.
11. Use `Literal` for processing status.
12. Use `TypedDict` for API metadata.
13. Define an embedding provider Protocol and implement two providers.
14. Combine the components into a small document-processing pipeline.

## 15. Completion Checklist

-   [ ] I can explain classes and objects.
-   [ ] I understand `self`, instance variables and class variables.
-   [ ] I understand public, internal and name-mangled attributes.
-   [ ] I can use inheritance and `super()`.
-   [ ] I can explain method overriding and duck typing.
-   [ ] I can design a system using composition.
-   [ ] I understand common dunder methods.
-   [ ] I can use properties and setters for validation.
-   [ ] I understand instance, class and static methods.
-   [ ] I can create dataclasses and use `default_factory`.
-   [ ] I understand frozen dataclasses and `__post_init__`.
-   [ ] I can use Optional, Union, Literal and Callable.
-   [ ] I understand TypedDict and Protocol.
-   [ ] I can combine these concepts in a small application.

## Module 03 Complete

You have covered object-oriented Python, data modelling and advanced
type hints. The next step is to apply these concepts in an integrated
project rather than only studying them independently.
