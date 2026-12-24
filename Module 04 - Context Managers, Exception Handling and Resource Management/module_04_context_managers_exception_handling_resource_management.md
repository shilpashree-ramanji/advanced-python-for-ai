# Module 04 — Context Managers, Exception Handling & Resource Management

## Learning objectives
By the end of this module, you should be able to handle exceptions, understand the exception hierarchy, raise custom errors, use context managers, manage files and multiple resources, and apply safe resource-management practices in AI applications.

## 04.01 — Exception Handling Fundamentals
An exception interrupts normal program execution when an operation cannot complete.

```python
try:
    page_count = int("12")
except ValueError as error:
    print("Invalid page count:", error)
```

- `try`: code that may fail.
- `except`: handles a matching exception.
- Common exceptions: `ValueError` (invalid value), `TypeError` (inappropriate type), `KeyError` (missing dictionary key), `IndexError` (invalid sequence index), `FileNotFoundError` (missing file), `ZeroDivisionError` (division by zero), `AttributeError` (missing attribute).

AI use case: document ingestion receives inconsistent metadata. Handle expected invalid records clearly rather than letting the whole pipeline fail unexpectedly.

## 04.02 — Multiple Exceptions and Exception Hierarchy
Multiple `except` blocks handle different failures. Python runs the first matching handler.

```python
try:
    pages = int(document["pages"])
except KeyError:
    print("Missing pages field")
except (ValueError, TypeError) as error:
    print("Invalid page count:", error)
```

Simplified hierarchy:

```text
BaseException
├── SystemExit
├── KeyboardInterrupt
├── GeneratorExit
└── Exception
    ├── ArithmeticError
    │   └── ZeroDivisionError
    ├── LookupError
    │   ├── IndexError
    │   └── KeyError
    ├── OSError
    │   └── FileNotFoundError
    ├── TypeError
    ├── ValueError
    └── AttributeError
```

Put specific handlers before broad handlers. Avoid catching `BaseException` for ordinary application recovery because it also catches process-control exceptions such as `KeyboardInterrupt` and `SystemExit`.

## 04.03 — `else` and `finally`
- `else` runs only when the `try` suite completes without an exception.
- `finally` runs when control leaves the `try` statement, whether successful or exceptional.

```python
try:
    pages = int("12")
except ValueError:
    print("Invalid input")
else:
    print("Valid pages:", pages)
finally:
    print("Validation attempt finished")
```

Execution:
- Success: `try` → `else` → `finally`
- Handled failure: `try` → `except` → `finally`
- Unhandled failure: `try` → `finally` → exception propagates

Use `finally` for cleanup. For standard resources such as files, a context manager is usually clearer.

## 04.04 — Raising Exceptions
Use `raise` when a function detects an invalid condition and cannot safely continue.

```python
def validate_chunk_size(chunk_size):
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    return chunk_size
```

A bare `raise` inside an active `except` handler re-raises the current exception with its traceback.

```python
try:
    value = int("not-a-number")
except ValueError:
    print("Logging conversion failure")
    raise
```

For RAG configuration, validate positive chunk size and `top_k`, ensure overlap is at least zero and smaller than chunk size, and constrain similarity thresholds to the range 0–1.

## 04.05 — Custom Exception Classes
Custom exceptions express application-specific failures.

```python
class DocumentError(Exception):
    pass

class InvalidDocumentError(DocumentError):
    pass

class UnsupportedFormatError(DocumentError):
    pass

class DocumentTooLargeError(DocumentError):
    pass
```

```python
def validate_document(name, size_mb, file_format):
    if not name:
        raise InvalidDocumentError("Document name is required")
    if size_mb > 50:
        raise DocumentTooLargeError("Document exceeds 50 MB")
    if file_format not in {"pdf", "txt", "docx"}:
        raise UnsupportedFormatError("Unsupported document format")
```

Callers can handle a specific error or the common `DocumentError` base class. Custom exceptions can store useful attributes and pass a readable message to `super().__init__(message)`.

## 04.06 — Context Managers
A context manager manages setup and cleanup around a block. The protocol uses:
- `__enter__()` on entry; its return value is assigned to the variable after `as`.
- `__exit__(exc_type, exc_value, traceback)` on exit, including when the block raises.

```python
class DocumentManager:
    def __enter__(self):
        print("Opening document session")
        return self

    def process(self):
        print("Processing document")

    def __exit__(self, exc_type, exc_value, traceback):
        print("Closing document session")
        if exc_type is not None:
            print("An exception occurred:", exc_value)
        return False

with DocumentManager() as document:
    document.process()
```

Returning `True` from `__exit__` suppresses an exception. Returning `False` or `None` allows it to propagate.

## 04.07 — `with` and File Resource Management
Manual file cleanup requires care:

```python
file = open("document.txt", "r", encoding="utf-8")
try:
    content = file.read()
finally:
    file.close()
```

Prefer:

```python
with open("document.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(file.closed)  # True
```

File modes:
| Mode | Meaning |
|---|---|
| `r` | Read; file must exist |
| `w` | Write; truncates an existing file |
| `a` | Append |
| `rb` | Read binary |
| `wb` | Write binary |

`with open(...)` closes the file when the block exits, including on exceptions.

## 04.08 — Building Custom Context Managers
A class becomes a context manager by implementing `__enter__` and `__exit__`.

```python
class EmbeddingSession:
    def __enter__(self):
        print("Loading embedding model")
        return self

    def generate_embedding(self, text):
        print("Generating embedding for:", text)
        return [0.21, 0.45, 0.67]

    def __exit__(self, exc_type, exc_value, traceback):
        print("Releasing embedding resources")
        if exc_type is not None:
            print("Error:", exc_value)
        return False

with EmbeddingSession() as session:
    vector = session.generate_embedding("Python for AI")
    print(vector)
```

`return self` exposes the manager instance inside the block. Cleanup belongs in `__exit__`.

## 04.09 — `contextlib`
The standard-library `contextlib` module provides helpers. `@contextmanager` turns a generator function into a context manager.

```python
from contextlib import contextmanager

@contextmanager
def embedding_session():
    print("Loading model")
    model = {"name": "sentence-transformer", "status": "ready"}
    try:
        yield model
    finally:
        print("Releasing model")

with embedding_session() as model:
    print(model["name"], model["status"])
```

Code before `yield` is setup; the yielded value is available after `as`; code after `yield` performs cleanup. An exception in the `with` block is thrown at the `yield` point. Unless handled and suppressed, it propagates. `contextlib` does not automatically manage resources: your code must still implement cleanup.

## 04.10 — Nested Context Managers
Multiple resources can be managed in nested blocks:

```python
with open("source.txt", "r", encoding="utf-8") as source:
    with open("destination.txt", "w", encoding="utf-8") as destination:
        destination.write(source.read())
```

Or in one statement:

```python
with open("source.txt", "r", encoding="utf-8") as source, \\
     open("destination.txt", "w", encoding="utf-8") as destination:
    destination.write(source.read().upper())
```

Managers are entered left to right and exited right to left. If entering a later manager fails, already-entered managers get their cleanup opportunity.

## 04.11 — Production-Level Resource Management
Production code combines resource management with validation, useful logging, specific exception handling and operational limits.

```python
import logging
from contextlib import contextmanager

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DocumentProcessingError(Exception):
    pass

@contextmanager
def document_session(name):
    logger.info("Starting document session: %s", name)
    try:
        yield
    finally:
        logger.info("Closing document session: %s", name)

def process_document(path):
    try:
        with document_session(path):
            with open(path, "r", encoding="utf-8") as file:
                content = file.read()

            if not content.strip():
                raise DocumentProcessingError("Document is empty")

            return {
                "document_name": path,
                "character_count": len(content),
                "status": "processed",
            }

    except FileNotFoundError as error:
        logger.exception("Document not found")
        raise DocumentProcessingError("Unable to locate document") from error
    except DocumentProcessingError:
        logger.exception("Document processing failed")
        raise
    except OSError as error:
        logger.exception("File operation failed")
        raise DocumentProcessingError("Document could not be read") from error
```

Production practices:
1. Use context managers to release resources predictably.
2. Handle expected exceptions specifically.
3. Preserve original causes with `raise HigherLevelError(...) from error`.
4. Set timeouts on external API calls.
5. Log useful events and safe metadata.
6. Never log API keys, access tokens, passwords or sensitive document contents.
7. Do not silently swallow errors.
8. Keep cleanup in `finally` or a context manager.

Example HTTP timeout (the URL below is illustrative):

```python
import requests

response = requests.post(
    "https://example.com/llm",
    json={"prompt": "Explain RAG"},
    timeout=30,
)
response.raise_for_status()
```

## Integrated AI Engineering Example
This example simulates document ingestion and metadata extraction. It does not call a real embedding model or LLM.

```python
import logging
from contextlib import contextmanager

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("document_pipeline")

class DocumentError(Exception):
    pass

class EmptyDocumentError(DocumentError):
    pass

@contextmanager
def processing_session(path):
    logger.info("Starting: %s", path)
    try:
        yield
    finally:
        logger.info("Finished session: %s", path)

def ingest_document(path):
    with processing_session(path):
        try:
            with open(path, "r", encoding="utf-8") as file:
                text = file.read()
        except OSError as error:
            raise DocumentError(f"Could not read {path}") from error

        if not text.strip():
            raise EmptyDocumentError(f"{path} contains no text")

        return {
            "path": path,
            "character_count": len(text),
            "status": "ready_for_chunking",
        }

if __name__ == "__main__":
    try:
        print(ingest_document("ai_document.txt"))
    except DocumentError as error:
        logger.error("Ingestion failed: %s", error)
```

A real RAG ingestion service would additionally need file-format parsing, chunking, embedding calls, vector-store operations, appropriate retries, timeouts and tests.

## Interview Questions and Answers

1. **What is an exception?** An event raised during execution that interrupts normal flow unless handled.
2. **What do `try` and `except` do?** `try` contains risky code; `except` handles a matching exception.
3. **Can a `try` have multiple handlers?** Yes. The first matching handler runs.
4. **Why put specific handlers first?** A broad handler could otherwise catch the exception before a specific handler.
5. **`Exception` vs `BaseException`?** `Exception` is the usual base for application errors; `BaseException` also includes process-control exceptions.
6. **When does `else` run?** Only when the `try` suite completes without an exception.
7. **When does `finally` run?** When control leaves the `try` statement, whether it succeeds or fails.
8. **What does `raise` do?** Raises an exception to report a failure.
9. **What does bare `raise` do?** Re-raises the active exception from its handler, preserving the traceback.
10. **Why define custom exceptions?** To describe domain-specific failures and allow meaningful handling.
11. **What is a context manager?** An object that defines setup and cleanup through the context manager protocol.
12. **What are `__enter__` and `__exit__`?** Entry and exit methods for a `with` block.
13. **What does `True` from `__exit__` mean?** It suppresses an exception from the block.
14. **Why is `with open()` safer?** The file is closed when the block exits, even if an exception occurs.
15. **What does `@contextmanager` do?** Converts a generator function into a context manager.
16. **What does `yield` do in that function?** Separates setup from the managed block and can provide its `as` value.
17. **In what order do multiple managers run?** Enter left to right; exit right to left.
18. **Why use API timeouts?** To prevent requests waiting indefinitely and bound resource usage.
19. **What is exception chaining?** Preserving the original error as the cause using `raise ... from error`.
20. **Why avoid secrets in logs?** Logs may be retained or accessed more broadly than the original secret.
21. **Does a context manager automatically clean up every resource?** No. Its implementation must perform the appropriate cleanup.

## Practical Exercises

1. Convert a string to an integer and handle `ValueError`.
2. Process document dictionaries and handle missing keys, invalid values and zero page counts separately.
3. Demonstrate `try`, `except`, `else` and `finally` for success and failure.
4. Write a function that raises `ValueError` for a non-positive chunk size.
5. Create a `DocumentError` base class and two child exceptions.
6. Create a class-based context manager that prints setup and cleanup messages.
7. Use `with open()` to write and read a text file.
8. Create a `@contextmanager` function that yields document metadata.
9. Use three context managers in one `with` statement.
10. Log failures and translate low-level file errors into a custom application exception.
11. Test valid, missing and empty document scenarios.
12. Add a timeout to an HTTP request and handle timeout failures separately.

## Final Revision Checklist

- [ ] I can explain exceptions and use `try` / `except`.
- [ ] I understand exception hierarchy and handler ordering.
- [ ] I know when `else` and `finally` execute.
- [ ] I can raise and re-raise exceptions.
- [ ] I can create custom exception classes.
- [ ] I understand the context manager protocol.
- [ ] I can use `with` for file handling.
- [ ] I can build a class-based context manager.
- [ ] I can use `contextlib.contextmanager`.
- [ ] I understand nested and multiple context managers.
- [ ] I can combine resource management, logging and exception handling in a production-style workflow.

**Module 04 complete.** Next: **Module 05 — Async Python, Concurrency, Threading, Multiprocessing and the Event Loop.**
