# Module 02 — Iterators, Generators & Decorators

**Purpose:** Understand Python's iteration protocol, lazy value production, generator lifecycle and reusable decorators. Each concept includes explanations, runnable code and AI Engineering use cases.

# Part A — Iterators

## 01. Iterables vs Iterators

An **iterable** is an object from which Python can obtain an iterator. Lists, tuples, strings, dictionaries, sets, ranges and file objects are common examples. An iterable commonly provides `__iter__()`.

An **iterator** produces one item at a time and maintains its current iteration state. It implements `__iter__()` (returns itself) and `__next__()` (returns the next item or raises `StopIteration`).

```python
documents = ["doc1.pdf", "doc2.pdf", "doc3.pdf"]

print(type(documents))                 # list
document_iterator = iter(documents)   # obtain an iterator

print(type(document_iterator))        # list_iterator
print(next(document_iterator))
print(next(document_iterator))
print(next(document_iterator))
```

Output:

```text
<class 'list'>
<class 'list_iterator'>
doc1.pdf
doc2.pdf
doc3.pdf
```

| Iterable | Iterator |
|---|---|
| Can provide an iterator | Produces the next item |
| Usually supports `iter()` | Supports `iter()` and `next()` |
| Often reusable | Usually exhausted after one pass |
| Example: a list | Example: `iter(a_list)` |

### Visual flow

```text
Iterable (list)
      |
    iter()
      v
   Iterator
      |
    next()
      v
    Item 1
      |
    next()
      v
    Item 2
      |
    next()
      v
 StopIteration
```

### AI Engineering use case

A document loader can expose an iterable of file paths or document records. A consumer can retrieve and process those records in sequence.

**Important:** An iterator does not automatically save memory. A list iterator still refers to its original list. Generators can produce values on demand.

**Remember:** An iterable can provide an iterator; an iterator returns the next item and remembers its state.

---

## 02. `iter()` and `next()`

`iter()` obtains an iterator from an iterable. `next()` asks an iterator for its next item.

```python
documents = ["invoice.pdf", "report.pdf", "contract.pdf"]
document_iterator = iter(documents)

print(next(document_iterator))
print(next(document_iterator))
print(next(document_iterator))
```

Output:

```text
invoice.pdf
report.pdf
contract.pdf
```

When no items remain, `next()` raises `StopIteration`.

```python
numbers = [10, 20]
iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))  # Raises StopIteration
```

You can supply a default value:

```python
numbers = [10, 20]
iterator = iter(numbers)

print(next(iterator, "No more numbers"))
print(next(iterator, "No more numbers"))
print(next(iterator, "No more numbers"))
```

Output:

```text
10
20
No more numbers
```

### How a `for` loop uses the protocol

This:

```python
for number in [10, 20, 30]:
    print(number)
```

is conceptually similar to:

```python
iterator = iter([10, 20, 30])

while True:
    try:
        number = next(iterator)
    except StopIteration:
        break

    print(number)
```

A real `for` loop uses Python's iteration machinery; this code is an explanatory model.

### AI Engineering use case

Manual `next()` calls can be useful when a consumer controls when it is ready to process another record, such as consuming a paginated or streaming data source.

**Remember:** `iter()` obtains an iterator; `next()` requests the next item; `StopIteration` signals completion.

---

## 03. Creating Custom Iterators

Create a custom iterator when you need to encapsulate your own iteration state or stopping rules.

A custom iterator implements `__iter__()` and `__next__()`.

```python
class NumberIterator:
    def __init__(self, start, end):
        self.current = start
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.end:
            raise StopIteration

        value = self.current
        self.current += 1
        return value


for number in NumberIterator(1, 4):
    print(number)
```

Output:

```text
1
2
3
```

The end boundary is exclusive, like `range(1, 4)`.

### State flow

```text
current = 1, end = 4
      |
 next() -> 1; current becomes 2
      |
 next() -> 2; current becomes 3
      |
 next() -> 3; current becomes 4
      |
 next() -> StopIteration
```

### Custom even-number iterator

```python
class EvenNumberIterator:
    def __init__(self, end):
        self.current = 2
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.end:
            raise StopIteration

        value = self.current
        self.current += 2
        return value


for number in EvenNumberIterator(10):
    print(number)
```

Output: `2, 4, 6, 8, 10`.

### AI Engineering use case

Custom iterators can encapsulate pagination, batch boundaries or domain-specific record retrieval. In real systems, check whether your file, database or API library already provides a suitable iterator before implementing your own.

**Remember:** A custom iterator owns its state and defines how and when the next item is returned.

# Part B — Generators

## 04. Generators and `yield`

A generator is an iterator that produces values on demand. A generator function uses `yield`.

### List-building function

```python
def create_uppercase_list(documents):
    results = []

    for document in documents:
        results.append(document.upper())

    return results


print(create_uppercase_list(["invoice", "report"]))
```

This builds the complete result list before returning it.

### Generator function

```python
def document_generator():
    yield "doc1.pdf"
    yield "doc2.pdf"
    yield "doc3.pdf"


documents = document_generator()

print(next(documents))
print(next(documents))
print(next(documents))
```

Output:

```text
doc1.pdf
doc2.pdf
doc3.pdf
```

Calling `document_generator()` creates a generator object; the function body starts when a value is requested.

### `return` vs `yield`

| `return` | `yield` |
|---|---|
| Ends function execution | Suspends generator execution |
| Returns from the function | Produces a value and pauses |
| Does not resume | Can resume on a later request |

### Pause and resume

```python
def document_generator():
    print("Starting")
    yield "doc1.pdf"

    print("Resuming")
    yield "doc2.pdf"

    print("Finished")


documents = document_generator()
print("Generator created")
print(next(documents))
print(next(documents))

try:
    next(documents)
except StopIteration:
    print("Generator exhausted")
```

### Generator with a loop

```python
def square_generator(limit):
    for number in range(1, limit + 1):
        yield number * number


for square in square_generator(5):
    print(square)
```

Output: `1, 4, 9, 16, 25`.

### AI Engineering use case

A generator can yield document paths or chunks incrementally to a downstream processing stage.

```python
def load_documents(paths):
    for path in paths:
        print(f"Loading {path}")
        yield path


for document_path in load_documents(
    ["invoice.pdf", "report.pdf", "contract.pdf"]
):
    print("Send to next stage:", document_path)
```

Generators avoid building a complete output list, but the rest of the pipeline can still retain data and consume memory.

**Remember:** `yield` produces a value and pauses execution; a later request resumes from that point.

---

## 05. Generator Expressions

A generator expression is a compact way to create a generator without defining a function with `yield`.

```python
# List comprehension: creates a list
squares_list = [number * number for number in range(1, 6)]

# Generator expression: creates a generator
squares_generator = (number * number for number in range(1, 6))
```

### Syntax

```python
(expression for item in iterable)
(expression for item in iterable if condition)
```

### Retrieve values one at a time

```python
squares = (number * number for number in range(1, 4))

print(type(squares))
print(next(squares))
print(next(squares))
print(next(squares))
```

### Filter values

```python
even_numbers = (
    number
    for number in range(1, 11)
    if number % 2 == 0
)

for number in even_numbers:
    print(number)
```

Output: `2, 4, 6, 8, 10`.

### List comprehension vs generator expression

| Feature | List comprehension | Generator expression |
|---|---|---|
| Syntax | `[ ... ]` | `( ... )` |
| Result | List | Generator |
| Evaluation | Eager | Lazy |
| Output | Builds complete list | Produces values on demand |
| Reuse | Can iterate repeatedly | One-pass iterator |

### Built-in functions

```python
document_sizes = [1024, 2048, 3072, 4096]
total_size = sum(size for size in document_sizes)
print(total_size)
```

Output: `10240`.

### AI Engineering use case

Filter PDF paths as they are consumed:

```python
documents = [
    "report.pdf",
    "notes.txt",
    "invoice.pdf",
    "image.png",
    "contract.pdf"
]

pdf_documents = (
    document
    for document in documents
    if document.endswith(".pdf")
)

for document in pdf_documents:
    print("Processing:", document)
```

This is useful for lightweight filtering in document ingestion workflows.

**Remember:** List comprehension builds a list; generator expression produces values lazily.

---

## 06. `yield from`

`yield from` delegates value production to another iterable or generator.

### Without `yield from`

```python
def numbers():
    for number in [1, 2, 3]:
        yield number
```

### With `yield from`

```python
def numbers():
    yield from [1, 2, 3]


for number in numbers():
    print(number)
```

Both produce the same values.

### Combine multiple generators

```python
def azure_documents():
    yield "azure_doc1.pdf"
    yield "azure_doc2.pdf"


def sharepoint_documents():
    yield "sharepoint_doc1.pdf"
    yield "sharepoint_doc2.pdf"


def all_documents():
    yield from azure_documents()
    yield from sharepoint_documents()


for document in all_documents():
    print(document)
```

Output:

```text
azure_doc1.pdf
azure_doc2.pdf
sharepoint_doc1.pdf
sharepoint_doc2.pdf
```

### Capture a subgenerator's return value

```python
def child_generator():
    yield 10
    yield 20
    return "Child completed"


def main_generator():
    result = yield from child_generator()
    print("Child result:", result)


for value in main_generator():
    print("Value:", value)
```

Output:

```text
Value: 10
Value: 20
Child result: Child completed
```

`yield from` also delegates generator operations such as `send()` and exception handling to the subiterator.

### AI Engineering use case

```text
Azure generator ───────┐
SharePoint generator ──┼──> Main generator ──> Unified document stream
Local file generator ──┘
```

A main ingestion generator can combine streams from multiple document sources without building an intermediate combined list.

**Remember:** `yield from` delegates yielding values to another iterable or generator.

---

## 07. Generator State and Lifecycle

A generator preserves its execution position and local variables while suspended.

Calling a generator function creates a generator object, but does not execute its body immediately.

### Four generator states

| State | Meaning |
|---|---|
| `GEN_CREATED` | Created but not yet started |
| `GEN_RUNNING` | Currently executing |
| `GEN_SUSPENDED` | Paused at a `yield` |
| `GEN_CLOSED` | Finished or closed |

### Lifecycle flow

```text
Function called
      |
      v
 GEN_CREATED
      |
    next()
      v
 GEN_RUNNING
      |
    yield
      v
GEN_SUSPENDED
      |
    next()
      v
 GEN_RUNNING
      |
  finished / close()
      v
  GEN_CLOSED
```

### Inspect generator state

```python
import inspect


def document_generator():
    yield "doc1.pdf"
    yield "doc2.pdf"


documents = document_generator()

print(inspect.getgeneratorstate(documents))

print(next(documents))
print(inspect.getgeneratorstate(documents))

print(next(documents))

try:
    next(documents)
except StopIteration:
    pass

print(inspect.getgeneratorstate(documents))
```

Expected states: `GEN_CREATED`, then `GEN_SUSPENDED`, then `GEN_CLOSED`.

### Local variables are preserved

```python
def counter():
    count = 1

    while count <= 3:
        yield count
        count += 1


numbers = counter()

print(next(numbers))
print(next(numbers))
print(next(numbers))
```

Output: `1, 2, 3`.

### Useful generator methods

| Method | Purpose |
|---|---|
| `next(gen)` | Resume and retrieve the next yielded value |
| `gen.send(value)` | Send a value into the suspended `yield` expression |
| `gen.throw(error)` | Raise an exception inside the generator |
| `gen.close()` | Close the generator |

Example:

```python
def number_receiver():
    received = yield "Ready to receive"
    yield f"Received: {received}"


generator = number_receiver()
print(next(generator))
print(generator.send(100))
```

Output:

```text
Ready to receive
Received: 100
```

A generator must be started before sending a non-`None` value.

### AI Engineering use case

A generator can preserve its current document and chunk position while a consumer processes each chunk. This is useful for incremental and streaming workflows.

**Remember:** A generator saves its execution position and local state while suspended, then resumes when requested.

# Part C — Decorators

## 08. Function Decorators

A decorator is a callable that takes another callable and returns a callable with added or modified behaviour.

Decorators help reuse behaviours such as logging, timing, validation and authentication.

### Basic structure

```python
def my_decorator(func):

    def wrapper(*args, **kwargs):
        # Additional behaviour before
        result = func(*args, **kwargs)
        # Additional behaviour after
        return result

    return wrapper
```

### First decorator

```python
def log_execution(func):

    def wrapper():
        print("Function execution started")
        func()
        print("Function execution completed")

    return wrapper


@log_execution
def greet():
    print("Hello! Welcome to AI Engineering.")


greet()
```

### What does `@` mean?

This:

```python
@log_execution
def greet():
    print("Hello")
```

is equivalent to:

```python
def greet():
    print("Hello")

greet = log_execution(greet)
```

### Support arguments and return values

```python
def log_execution(func):

    def wrapper(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        result = func(*args, **kwargs)
        print("Function completed")
        return result

    return wrapper


@log_execution
def add(a, b):
    return a + b


print(add(10, 20))
```

### AI Engineering use case

```python
def log_execution(func):

    def wrapper(*args, **kwargs):
        print(f"[LOG] Starting {func.__name__}")
        result = func(*args, **kwargs)
        print(f"[LOG] Completed {func.__name__}")
        return result

    return wrapper


@log_execution
def generate_embeddings(text):
    print(f"Generating embeddings for: {text}")
    return "embedding_vector"


@log_execution
def query_llm(question):
    print(f"Sending question to LLM: {question}")
    return "AI response"
```

A production logger should avoid exposing secrets, private user data or sensitive prompts. Consider how exceptions should be logged too.

**Remember:** A decorator wraps a callable to add reusable behaviour without changing its original implementation.

---

## 09. Decorators with Arguments

A parameterized decorator accepts configuration, such as a logging level or retry count.

Example usage:

```python
@log_execution("INFO")
def load_document():
    ...
```

This needs three layers:

1. Decorator factory — accepts configuration.
2. Decorator — receives the function.
3. Wrapper — executes the extra behaviour and calls the function.

### Configurable logging decorator

```python
def log_execution(level):

    def decorator(func):

        def wrapper(*args, **kwargs):
            print(f"[{level}] Starting {func.__name__}")
            result = func(*args, **kwargs)
            print(f"[{level}] Completed {func.__name__}")
            return result

        return wrapper

    return decorator


@log_execution("INFO")
def load_document(document_name):
    print(f"Loading document: {document_name}")
    return "Loaded successfully"


@log_execution("DEBUG")
def generate_embeddings(text):
    print(f"Generating embeddings for: {text}")
    return "Embedding generated"


print(load_document("invoice.pdf"))
print(generate_embeddings("Python is powerful"))
```

### Why does the wrapper remember `level`?

The wrapper accesses `level` from the enclosing factory function. This is a closure. The configuration remains available when the wrapper is called later.

### Simplified retry decorator

```python
import time


def retry(retries):

    def decorator(func):

        def wrapper(*args, **kwargs):
            for attempt in range(1, retries + 1):
                try:
                    print(f"Attempt {attempt}")
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == retries:
                        raise
                    time.sleep(1)

        return wrapper

    return decorator


@retry(retries=3)
def call_llm():
    print("Calling LLM API")
    return "AI response"


print(call_llm())
```

This is a teaching example. Production retries should target transient errors, use bounded backoff and jitter, respect rate limits, and consider whether the operation is safe to repeat.

### AI Engineering use case

Parameterized decorators can configure retry counts, logging levels, timeouts, caching policies or rate limits for different AI functions.

**Remember:** Factory = configuration; decorator = function; wrapper = execution.

---

## 10. Multiple and Nested Decorators

### Stacking decorators

Python allows multiple decorators on one function:

```python
@decorator_one
@decorator_two
def my_function():
    print("Executing")
```

This is equivalent to:

```python
my_function = decorator_one(decorator_two(my_function))
```

- Decorators are applied from bottom to top.
- The top wrapper is entered first when the decorated function is called.
- The call returns through the inner wrapper and then the outer wrapper.

### Logging and timing decorators

```python
import time


def log_execution(func):

    def wrapper(*args, **kwargs):
        print(f"[LOG] Starting {func.__name__}")
        result = func(*args, **kwargs)
        print(f"[LOG] Completed {func.__name__}")
        return result

    return wrapper


def timer(func):

    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"[TIME] {func.__name__} took {elapsed:.2f} seconds")
        return result

    return wrapper


@log_execution
@timer
def generate_embeddings(text):
    print(f"Generating embeddings for: {text}")
    time.sleep(1)
    return "Embedding generated successfully"


result = generate_embeddings("Python is powerful")
print("Result:", result)
```

Without `functools.wraps`, the inner function name may appear as `"wrapper"` in these log messages. The next concept addresses that.

### Nested functions vs stacked decorators

- A nested function is defined inside another function. A decorator commonly defines an inner `wrapper`.
- Stacked decorators means applying several decorators to one function using multiple `@` lines.

### AI Engineering use case

```text
Caller
  |
  v
Logging wrapper
  |
  v
Timing wrapper
  |
  v
Retry wrapper
  |
  v
LLM request
```

Order matters. A timer outside a retry wrapper can measure the total time including retries; a timer inside can measure individual attempts.

**Remember:** The bottom decorator is applied first; the top wrapper is entered first.

---

## 11. `functools.wraps`

### The metadata problem

Without `wraps`, inspecting a decorated function can show the wrapper's name and documentation instead of the original function's metadata.

```python
def log_execution(func):

    def wrapper(*args, **kwargs):
        print("Starting execution")
        result = func(*args, **kwargs)
        print("Execution completed")
        return result

    return wrapper


@log_execution
def generate_embeddings(text):
    """Generate embeddings for the given text."""
    return "Embedding generated"


print(generate_embeddings.__name__)
print(generate_embeddings.__doc__)
```

Output:

```text
wrapper
None
```

### Use `functools.wraps`

```python
from functools import wraps


def log_execution(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Starting execution")
        result = func(*args, **kwargs)
        print("Execution completed")
        return result

    return wrapper


@log_execution
def generate_embeddings(text: str) -> str:
    """Generate embeddings for the given text."""
    return "Embedding generated"


print("Name:", generate_embeddings.__name__)
print("Documentation:", generate_embeddings.__doc__)
print("Annotations:", generate_embeddings.__annotations__)
print("Original function:", generate_embeddings.__wrapped__)
```

Expected metadata:

```text
Name: generate_embeddings
Documentation: Generate embeddings for the given text.
Annotations: {'text': <class 'str'>, 'return': <class 'str'>}
```

The representation of `__wrapped__` varies.

### What does `wraps` preserve?

It copies standard metadata such as the name, qualified name, documentation string, module, annotations and relevant attributes. It also sets `__wrapped__` to the original function.

It does not remove the wrapper or make the decorated function identical to the original.

### AI Engineering use case

Frameworks and tools often inspect function names, signatures, annotations and documentation. `@wraps` helps decorated functions remain understandable to debugging, documentation and introspection tools.

**Remember:** Put `@wraps(func)` directly above the wrapper to preserve the original function's metadata.

# Part D — Integrated AI Engineering Example

## Small document-processing pipeline

This example combines iterators, generators, generator expressions and decorators.

```python
from functools import wraps


def log_execution(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Starting {func.__name__}")
        result = func(*args, **kwargs)
        print(f"[LOG] Completed {func.__name__}")
        return result

    return wrapper


def load_documents(document_paths):
    for path in document_paths:
        yield path


document_paths = [
    "invoice.pdf",
    "notes.txt",
    "report.pdf",
    "contract.pdf"
]

pdf_paths = (
    path for path in document_paths
    if path.endswith(".pdf")
)


@log_execution
def process_document(path):
    print(f"Extracting text from {path}")
    return f"Processed: {path}"


for document in load_documents(pdf_paths):
    result = process_document(document)
    print(result)
```

### Architecture

```text
Document paths
      |
      v
Generator expression
(filter PDF files)
      |
      v
Document generator
(yield one path)
      |
      v
Processing function
      |
      v
Logging decorator
      |
      v
Extract / process document
      |
      v
Return result
```

This is a teaching example, not a complete production RAG pipeline. A real application would add parsing, chunking, embeddings, error handling, retries, observability and storage.

# Part E — Practical Exercises

1. **Iterator:** Create an iterator from `["a.pdf", "b.pdf", "c.pdf"]`. Retrieve the first item with `next()`, then use a `for` loop to print the remaining items.
2. **Custom iterator:** Create an iterator that yields odd numbers from 1 through 9. Implement `__iter__()` and `__next__()`.
3. **Generator:** Write a generator that yields document names from 1 through 5.
4. **Generator expression:** Take numbers from 1 through 20, keep numbers divisible by 3 and yield their squares. Expected: `9, 36, 81, 144, 225, 324`.
5. **`yield from`:** Create two generators—one for Python documents and one for AI documents—and combine them with `yield from`.
6. **Generator state:** Use `inspect.getgeneratorstate()` to observe a generator before starting, while suspended and after it finishes.
7. **Function decorator:** Write a decorator that prints a start message and completion message around a function call. Preserve the original return value.
8. **Decorator factory:** Create `@repeat(times=3)` so that it calls the decorated function three times.
9. **Multiple decorators:** Apply logging and timing decorators to the same function. Observe their execution order.
10. **`functools.wraps`:** Decorate a function with `@wraps(func)`. Verify its `__name__`, `__doc__` and `__annotations__`.

# Part F — Interview Revision

1. **Iterable vs iterator?** An iterable can provide an iterator; an iterator produces the next item and maintains iteration state.
2. **What does `iter()` do?** Obtains an iterator from an iterable.
3. **What does `next()` do?** Requests the next item; raises `StopIteration` when exhausted unless a default is supplied.
4. **What is a generator?** An iterator created by a generator function or generator expression that produces values on demand.
5. **`return` vs `yield`?** `return` ends the function; `yield` produces a value and suspends generator execution.
6. **Lazy evaluation?** Delaying production of a value until it is requested.
7. **What is `yield from`?** Delegates value production to another iterable or generator.
8. **Generator states?** `GEN_CREATED`, `GEN_RUNNING`, `GEN_SUSPENDED`, `GEN_CLOSED`.
9. **What is a decorator?** A callable that takes another callable and returns a callable with added or modified behaviour.
10. **What is a decorator factory?** An outer function that accepts configuration and returns a decorator.
11. **Order of stacked decorators?** Applied bottom to top; the top wrapper is entered first when called.
12. **Why use `functools.wraps`?** To preserve original function metadata on the wrapper and set `__wrapped__` to the original function.

# Final Revision Sheet

| Concept | Remember |
|---|---|
| Iterable | Can provide an iterator |
| Iterator | Returns next item and tracks iteration state |
| `iter()` | Obtains an iterator |
| `next()` | Requests the next item |
| `StopIteration` | Signals iteration completion |
| Custom iterator | Implements `__iter__()` and `__next__()` |
| Generator | Iterator that produces values on demand |
| `yield` | Produces a value and suspends execution |
| Generator expression | Compact lazy generator syntax |
| `yield from` | Delegates value production |
| Generator lifecycle | Created → Running → Suspended → Closed |
| Decorator | Wraps a callable with additional behaviour |
| Decorator factory | Accepts decorator configuration |
| Stacked decorators | Compose multiple wrappers |
| `functools.wraps` | Preserves original function metadata |

## Module 02 completion checklist

- [ ] I can explain iterable vs iterator.
- [ ] I can use `iter()` and `next()`.
- [ ] I can create a custom iterator.
- [ ] I can write generator functions with `yield`.
- [ ] I understand generator expressions.
- [ ] I can use `yield from`.
- [ ] I understand generator state and lifecycle.
- [ ] I can write function decorators.
- [ ] I can create decorators with arguments.
- [ ] I understand stacked decorator order.
- [ ] I use `functools.wraps` in reusable decorators.
- [ ] I have completed the integrated pipeline example.
- [ ] I have practised the exercises.

## Final takeaway

Iterators and generators help control how data is retrieved and produced. Decorators add reusable behaviour around functions. Together, these concepts are useful for modular document pipelines, streaming workflows, API integrations and maintainable AI applications.
