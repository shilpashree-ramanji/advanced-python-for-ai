# Module 05 — Async Python and Concurrency
## Complete Study Guide for AI Engineering

This guide consolidates the 11 lessons in Module 05 into a practical reference for asynchronous AI applications, especially document-ingestion and RAG workflows.

## Learning outcomes

- Explain synchronous/asynchronous execution and blocking/non-blocking I/O.
- Choose between asyncio, threading, and multiprocessing.
- Write and schedule coroutines and understand the event loop.
- Make concurrent asynchronous API calls.
- Limit concurrency, handle timeouts, retry transient failures, and log errors.
- Recognize where asynchronous programming helps in AI engineering—and where it does not.

---

# 01. Synchronous vs Asynchronous

Synchronous code runs one operation at a time. The next operation waits until the current operation finishes.

```python
import time

def fetch_document(document_id):
    print(f"Fetching document {document_id}")
    time.sleep(2)
    return f"Document {document_id}"

def main():
    start = time.perf_counter()
    results = [fetch_document(i) for i in range(1, 4)]
    print(results)
    print("Elapsed:", round(time.perf_counter() - start, 2))

if __name__ == "__main__":
    main()
```

The three waits happen one after another, so the total delay is approximately six seconds.

Asynchronous code can suspend a task while it waits, allowing the event loop to run another task.

```python
import asyncio
import time

async def fetch_document(document_id):
    print(f"Fetching document {document_id}")
    await asyncio.sleep(2)
    return f"Document {document_id}"

async def main():
    start = time.perf_counter()
    results = await asyncio.gather(
        fetch_document(1),
        fetch_document(2),
        fetch_document(3),
    )
    print(results)
    print("Elapsed:", round(time.perf_counter() - start, 2))

if __name__ == "__main__":
    asyncio.run(main())
```

The waits overlap, so elapsed time is approximately two seconds.

**Remember:**
- `async def` defines a coroutine function.
- Calling it creates a coroutine object; it does not immediately execute the body.
- `await` suspends the current coroutine while an awaitable completes.
- `asyncio.run()` runs the top-level coroutine and manages the event loop.
- Async I/O concurrency does not automatically mean CPU parallelism.

**AI application:** A RAG service can retrieve several documents or call several independent services concurrently when those operations are I/O-bound.

---

# 02. Blocking vs Non-blocking Operations

A blocking operation holds up the current thread until it finishes.

```python
import time

def blocking_operation():
    print("Started")
    time.sleep(3)  # Blocks the thread.
    print("Finished")
```

A non-blocking asynchronous wait suspends the coroutine without blocking the event-loop thread.

```python
import asyncio

async def non_blocking_operation():
    print("Started")
    await asyncio.sleep(3)
    print("Finished")
```

An `async def` function can still block the event loop if it calls blocking code:

```python
import asyncio
import time

async def bad_async_function():
    time.sleep(5)  # Blocks the event-loop thread!
```

Calling a synchronous HTTP client such as `requests` directly inside an async route can also block the event loop.

**Rule of thumb:** use async-compatible I/O libraries with `await`. If a blocking operation cannot be replaced, consider offloading it with a mechanism such as `asyncio.to_thread()`.

**AI application:** A FastAPI endpoint that calls a synchronous model-provider client can block other requests handled by the same event loop.

---

# 03. Threading Fundamentals

Threads are execution paths inside one process. Threads share the process's memory.

```python
import threading
import time

def download_file(file_id):
    print(f"Downloading {file_id} on {threading.current_thread().name}")
    time.sleep(2)
    print(f"Downloaded {file_id}")

def main():
    threads = []

    for file_id in range(1, 4):
        thread = threading.Thread(target=download_file, args=(file_id,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    print("All downloads completed")

if __name__ == "__main__":
    main()
```

- `threading.Thread(...)` creates a thread.
- `start()` starts it.
- `join()` waits for it to finish.

Threading is commonly useful for I/O-bound work such as file access and network calls.

### The GIL

In conventional CPython builds, the Global Interpreter Lock generally prevents multiple threads from executing Python bytecode simultaneously within one process. Threads can still overlap I/O waits. Some native libraries release the GIL, and free-threaded CPython builds behave differently.

Threads share memory. Concurrent updates to shared mutable state can cause race conditions; use synchronization primitives such as locks when needed.

**AI application:** Threading can help integrate synchronous I/O libraries or overlap independent file/network operations.

---

# 04. Multiprocessing Fundamentals

Multiprocessing uses separate processes. Each process has its own Python interpreter and memory space.

```python
import multiprocessing
import os

def calculate_square(number):
    result = number * number
    print(
        f"Process {multiprocessing.current_process().name} "
        f"(PID {os.getpid()}): {number} squared = {result}"
    )

def main():
    processes = []

    for number in range(1, 4):
        process = multiprocessing.Process(
            target=calculate_square,
            args=(number,),
        )
        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    print("All processes completed")

if __name__ == "__main__":
    main()
```

The `if __name__ == "__main__":` guard is especially important on platforms such as macOS that use the `spawn` start method by default. It prevents child processes from recursively executing process-creation code.

For CPU-bound Python work, separate processes can use multiple CPU cores. A pool can distribute work:

```python
from multiprocessing import Pool

def square(number):
    return number * number

if __name__ == "__main__":
    with Pool() as pool:
        results = pool.map(square, [1, 2, 3, 4])

    print(results)
```

Processes have isolation, but starting them and transferring data between them has overhead.

**AI application:** CPU-heavy document parsing or transformations may benefit from multiprocessing if profiling shows that CPU work is the bottleneck.

---

# 05. Asyncio Fundamentals

`asyncio` is Python's framework for concurrent programming with `async` and `await`, particularly suited to I/O-bound workloads.

```python
import asyncio

async def task(name, delay):
    print(f"{name} started")
    await asyncio.sleep(delay)
    print(f"{name} completed")
    return f"{name} result"

async def main():
    # These are awaited sequentially.
    result1 = await task("Task 1", 2)
    result2 = await task("Task 2", 1)
    print(result1, result2)

if __name__ == "__main__":
    asyncio.run(main())
```

To overlap independent operations:

```python
import asyncio

async def task(name, delay):
    await asyncio.sleep(delay)
    return f"{name} result"

async def main():
    results = await asyncio.gather(
        task("Task 1", 2),
        task("Task 2", 1),
    )
    print(results)

if __name__ == "__main__":
    asyncio.run(main())
```

Core concepts:
- **Coroutine:** asynchronous computation defined with `async def`.
- **Event loop:** schedules and runs asynchronous work.
- **Task:** schedules a coroutine to run on the event loop.
- `asyncio.run()`: entry point for running an async program.
- `asyncio.create_task()`: schedules a coroutine as a task.
- `asyncio.gather()`: awaits multiple awaitables together.

Writing `await` does not make several sequential operations concurrent. Schedule or gather independent operations when overlap is appropriate.

---

# 06. Coroutines and `await`

Calling a coroutine function creates a coroutine object. Its body does not run just because it was called.

```python
async def get_data():
    return "data"

coroutine_object = get_data()
```

The coroutine must be awaited or scheduled.

```python
import asyncio

async def get_data():
    await asyncio.sleep(1)
    return "data"

async def main():
    result = await get_data()
    print(result)

if __name__ == "__main__":
    asyncio.run(main())
```

`await` pauses the current coroutine until the awaited object completes. While it is suspended, the event loop can run other ready tasks.

Common awaitables:
- Coroutine objects.
- `asyncio.Task` objects.
- `asyncio.Future` objects.

An ordinary integer or string is not awaitable.

Coroutine lifecycle states include created, running, suspended, and closed. Python exposes state inspection through `inspect.getcoroutinestate()`.

```python
import asyncio
import inspect

async def sample():
    await asyncio.sleep(1)

async def main():
    coro = sample()
    print(inspect.getcoroutinestate(coro))  # CORO_CREATED

    task = asyncio.create_task(coro)
    await asyncio.sleep(0)
    print(inspect.getcoroutinestate(coro))  # Usually CORO_SUSPENDED

    await task
    print(inspect.getcoroutinestate(coro))  # CORO_CLOSED

if __name__ == "__main__":
    asyncio.run(main())
```

Do not leave a coroutine object unused; an unawaited coroutine can produce a runtime warning.

---

# 07. Event Loop Internals

The event loop is the scheduler for asyncio tasks.

At a high level:
1. A coroutine is scheduled.
2. It runs until it completes or reaches an `await` that suspends it.
3. The event loop can run other ready tasks.
4. When the awaited operation becomes ready, the suspended coroutine can resume.
5. The loop continues until the work is complete.

```python
import asyncio

async def worker(name, delay):
    print(f"{name}: started")
    await asyncio.sleep(delay)
    print(f"{name}: resumed")
    return name

async def main():
    loop = asyncio.get_running_loop()
    print("Event loop:", loop)

    task1 = asyncio.create_task(worker("A", 2))
    task2 = asyncio.create_task(worker("B", 1))

    results = await asyncio.gather(task1, task2)
    print(results)

if __name__ == "__main__":
    asyncio.run(main())
```

Important APIs:
- `asyncio.run(main())`: creates and manages the loop for the top-level program.
- `asyncio.get_running_loop()`: gets the loop running in the current thread.
- `asyncio.create_task(coro)`: schedules a coroutine.

A blocking call such as `time.sleep()` inside a coroutine blocks the event-loop thread. Other tasks on that loop cannot make progress during that time.

---

# 08. Asyncio Tasks and `gather`

A Task wraps a coroutine scheduled on the event loop.

```python
import asyncio

async def fetch_document(document_id):
    await asyncio.sleep(2)
    return f"Document {document_id}"

async def main():
    task1 = asyncio.create_task(fetch_document(1))
    task2 = asyncio.create_task(fetch_document(2))
    task3 = asyncio.create_task(fetch_document(3))

    results = await asyncio.gather(task1, task2, task3)
    print(results)

if __name__ == "__main__":
    asyncio.run(main())
```

`asyncio.gather()`:
- Awaits multiple awaitables together.
- Returns results in input order, not completion order.
- By default, propagates an exception to the caller.
- Does not automatically cancel all other submitted awaitables merely because one raises; they may continue.
- With `return_exceptions=True`, returns exceptions as elements in the result list.

```python
import asyncio

async def work(value):
    if value == 2:
        raise ValueError("Invalid value")
    await asyncio.sleep(1)
    return value * 10

async def main():
    results = await asyncio.gather(
        work(1),
        work(2),
        work(3),
        return_exceptions=True,
    )

    for result in results:
        if isinstance(result, Exception):
            print("Failed:", result)
        else:
            print("Succeeded:", result)

if __name__ == "__main__":
    asyncio.run(main())
```

**AI application:** A RAG application can retrieve from independent sources concurrently, then combine results before reranking or generation.

---

# 09. Asynchronous API Calls

A synchronous HTTP client blocks while waiting for a response. Use an async-compatible client for asynchronous HTTP requests.

Install HTTPX:

```bash
python3 -m pip install httpx
```

One request:

```python
import asyncio
import httpx

async def fetch_post(post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(url)
        response.raise_for_status()
        return response.json()

async def main():
    post = await fetch_post(1)
    print(post)

if __name__ == "__main__":
    asyncio.run(main())
```

Multiple requests using one shared client:

```python
import asyncio
import httpx

async def fetch_post(client, post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = await client.get(url)
    response.raise_for_status()
    return response.json()

async def main():
    async with httpx.AsyncClient(timeout=10) as client:
        results = await asyncio.gather(
            fetch_post(client, 1),
            fetch_post(client, 2),
            fetch_post(client, 3),
        )

    for result in results:
        print(result["id"], result["title"])

if __name__ == "__main__":
    asyncio.run(main())
```

Good practices:
- Reuse a shared client for related requests so connection pooling can be reused.
- Set sensible timeouts.
- Call `raise_for_status()` to handle unsuccessful HTTP status codes.
- Handle expected HTTP and network exceptions.
- Never log API keys or access tokens.

**AI application:** An async application can call embedding APIs, model APIs, metadata services, or document stores concurrently when the client libraries support async I/O.

---

# 10. Concurrency vs Parallelism

**Concurrency** means multiple tasks can make progress during overlapping periods. They may take turns on one thread.

**Parallelism** means multiple operations execute at the same time, typically on different CPU cores or processors.

| Approach | Typical strength | Execution model |
|---|---|---|
| `asyncio` | I/O-bound concurrency | Tasks scheduled on an event loop |
| Threading | I/O-bound work with synchronous libraries | Multiple threads in one process |
| Multiprocessing | CPU-bound Python work | Separate processes |

A possible AI document-ingestion design:
1. Fetch source documents using async I/O.
2. Perform CPU-heavy parsing using processes if profiling shows a benefit.
3. Call embedding APIs asynchronously.
4. Store vectors using an async-compatible database client.

Choose based on the actual bottleneck, not simply because the workload is an AI workload.

---

# 11. Production Async Python for AI Engineering

Production async applications need concurrency limits, timeouts, retry policies, clear error handling, and useful logs.

## 11.1 Limit concurrency with a semaphore

```python
import asyncio

semaphore = asyncio.Semaphore(3)

async def call_service(document_id):
    async with semaphore:
        print(f"Processing document {document_id}")
        await asyncio.sleep(1)
        return f"Result {document_id}"

async def main():
    results = await asyncio.gather(
        *(call_service(i) for i in range(10))
    )
    print(results)

if __name__ == "__main__":
    asyncio.run(main())
```

The semaphore allows at most three tasks into the protected section at a time.

## 11.2 Set timeouts

```python
import asyncio

async def slow_operation():
    await asyncio.sleep(10)
    return "Completed"

async def main():
    try:
        result = await asyncio.wait_for(slow_operation(), timeout=3)
        print(result)
    except asyncio.TimeoutError:
        print("Operation timed out")

if __name__ == "__main__":
    asyncio.run(main())
```

A timeout prevents an operation from waiting indefinitely. In modern Python, `asyncio.TimeoutError` is an alias of the built-in `TimeoutError`.

## 11.3 Retry transient failures with exponential backoff

```python
import asyncio

async def unreliable_operation():
    # Replace with a real request.
    raise ConnectionError("Temporary connection problem")

async def call_with_retry(max_retries=3):
    for attempt in range(1, max_retries + 1):
        try:
            return await unreliable_operation()
        except (ConnectionError, TimeoutError):
            if attempt == max_retries:
                raise

            delay = 2 ** (attempt - 1)
            print(f"Retrying in {delay} seconds")
            await asyncio.sleep(delay)

async def main():
    try:
        print(await call_with_retry())
    except (ConnectionError, TimeoutError) as error:
        print("Request failed:", error)

if __name__ == "__main__":
    asyncio.run(main())
```

Exponential backoff increases the delay between attempts: 1 second, 2 seconds, 4 seconds, and so on. Production systems should consider jitter, provider-specific rate limits, and whether an operation is safe to retry. Retry transient errors, not permanent failures.

## 11.4 Use logging

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)

logger.info("Ingestion started")
logger.warning("Temporary API issue")
logger.exception("Unexpected processing failure")
```

Use useful logs, but never log credentials, API keys, or sensitive document content unnecessarily.

## 11.5 Complete simulated AI document-ingestion pipeline

This program combines the module's main concepts. It simulates embedding generation; it does not call a real embedding model.

```python
import asyncio
import logging
import random
import time
from dataclasses import dataclass
from typing import Optional

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger("rag_ingestion")

MAX_CONCURRENT_REQUESTS = 3
MAX_RETRIES = 3
REQUEST_TIMEOUT = 3
semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)


class EmbeddingAPIError(Exception):
    pass


class TransientAPIError(EmbeddingAPIError):
    pass


class EmbeddingTimeoutError(EmbeddingAPIError):
    pass


@dataclass
class Document:
    document_id: int
    content: str


@dataclass
class ProcessingResult:
    document_id: int
    status: str
    embedding: Optional[list[float]] = None
    error: Optional[str] = None


async def call_embedding_api(document: Document) -> list[float]:
    logger.info("Calling embedding API for document %s", document.document_id)
    await asyncio.sleep(random.uniform(0.5, 2.0))

    if random.random() < 0.20:
        raise TransientAPIError(
            f"Temporary API failure for document {document.document_id}"
        )

    # Simulated vector, not a real model embedding.
    return [round(random.uniform(0, 1), 4) for _ in range(5)]


async def generate_embedding(document: Document) -> list[float]:
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            logger.info(
                "Document %s | Attempt %s",
                document.document_id,
                attempt,
            )

            embedding = await asyncio.wait_for(
                call_embedding_api(document),
                timeout=REQUEST_TIMEOUT,
            )

            logger.info("Embedding generated for document %s", document.document_id)
            return embedding

        except asyncio.TimeoutError as error:
            logger.warning("Timeout for document %s", document.document_id)
            if attempt == MAX_RETRIES:
                raise EmbeddingTimeoutError(
                    f"Document {document.document_id} timed out"
                ) from error

        except TransientAPIError as error:
            logger.warning(
                "Transient failure for document %s: %s",
                document.document_id,
                error,
            )
            if attempt == MAX_RETRIES:
                raise

        if attempt < MAX_RETRIES:
            delay = 2 ** (attempt - 1)
            logger.info(
                "Retrying document %s after %s seconds",
                document.document_id,
                delay,
            )
            await asyncio.sleep(delay)

    raise EmbeddingAPIError(
        f"Embedding generation failed for document {document.document_id}"
    )


async def process_document(document: Document) -> ProcessingResult:
    logger.info("Waiting for an embedding slot: document %s", document.document_id)

    try:
        async with semaphore:
            logger.info("Processing document %s", document.document_id)
            embedding = await generate_embedding(document)
            return ProcessingResult(
                document_id=document.document_id,
                status="SUCCESS",
                embedding=embedding,
            )

    except EmbeddingAPIError as error:
        logger.error("Document %s failed: %s", document.document_id, error)
        return ProcessingResult(
            document_id=document.document_id,
            status="FAILED",
            error=str(error),
        )

    except Exception as error:
        logger.exception("Unexpected error for document %s", document.document_id)
        return ProcessingResult(
            document_id=document.document_id,
            status="FAILED",
            error=str(error),
        )


async def run_ingestion_pipeline():
    documents = [
        Document(i, f"This is sample document content {i}")
        for i in range(1, 11)
    ]

    logger.info("Starting document ingestion pipeline")
    start_time = time.perf_counter()

    tasks = [
        asyncio.create_task(process_document(document))
        for document in documents
    ]

    results = await asyncio.gather(*tasks)
    elapsed = time.perf_counter() - start_time
    return results, elapsed


async def main():
    results, elapsed = await run_ingestion_pipeline()

    successful = [r for r in results if r.status == "SUCCESS"]
    failed = [r for r in results if r.status == "FAILED"]

    print("\\n" + "=" * 55)
    print("DOCUMENT INGESTION SUMMARY")
    print("=" * 55)
    print("Total documents:", len(results))
    print("Successful:", len(successful))
    print("Failed:", len(failed))
    print("Execution time:", round(elapsed, 2), "seconds")

    print("\\nSUCCESSFUL DOCUMENTS")
    for result in successful:
        print(f"Document {result.document_id} | Embedding: {result.embedding}")

    print("\\nFAILED DOCUMENTS")
    for result in failed:
        print(f"Document {result.document_id} | Error: {result.error}")

    print("\\nPipeline execution completed.")


if __name__ == "__main__":
    asyncio.run(main())
```

### Production refinement: release the semaphore during retry waits

In the integrated example, the semaphore is held while a request retries and waits during backoff. That is simple, but can unnecessarily occupy a concurrency slot. A more efficient pattern acquires the semaphore for each API attempt and releases it before waiting to retry:

```python
async def generate_embedding_with_slot(document, semaphore):
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            async with semaphore:
                return await asyncio.wait_for(
                    call_embedding_api(document),
                    timeout=REQUEST_TIMEOUT,
                )
        except (TransientAPIError, asyncio.TimeoutError):
            if attempt == MAX_RETRIES:
                raise
            await asyncio.sleep(2 ** (attempt - 1))
```

In a real implementation, preserve the distinction between retryable transient errors, timeouts, and permanent errors, and apply the provider's rate-limit policy.

---

# Interview Questions and Answers

**1. What is the difference between synchronous and asynchronous programming?**  
Synchronous execution waits for one operation to finish before moving to the next. Asynchronous execution lets a coroutine suspend during an awaitable operation so other tasks can make progress.

**2. Does `async` automatically make code concurrent?**  
No. `async def` defines a coroutine function. Independent coroutines need to be scheduled or awaited appropriately to overlap.

**3. What is an event loop?**  
The scheduler that runs asyncio tasks, suspends them while they wait, and resumes them when their awaited operations become ready.

**4. What is the difference between a coroutine and a Task?**  
A coroutine represents asynchronous computation. A Task schedules a coroutine to run on the event loop and tracks its execution.

**5. What is the difference between `asyncio.gather()` and `asyncio.create_task()`?**  
`create_task()` schedules a coroutine as a Task. `gather()` awaits multiple awaitables together and collects their results.

**6. What is a semaphore?**  
A semaphore limits how many tasks can enter a protected section concurrently. It helps control API request concurrency and avoid overloading a dependency.

**7. Why are timeouts important?**  
They prevent operations from waiting indefinitely and help an application recover from slow or unresponsive dependencies.

**8. What is exponential backoff?**  
It increases the delay between retries, often doubling it after each failure, reducing pressure on a struggling dependency.

**9. When would you use threading instead of asyncio?**  
Threading is useful when working with synchronous I/O libraries or APIs that do not provide asynchronous interfaces.

**10. When would you use multiprocessing?**  
For CPU-bound Python work that can benefit from separate processes and multiple CPU cores, while accounting for startup and data-transfer costs.

**11. Does asyncio provide CPU parallelism?**  
Not by itself. Asyncio primarily provides concurrency through cooperative scheduling on an event loop. CPU-bound work can block the loop unless offloaded.

**12. Why should blocking calls be avoided in async endpoints?**  
A blocking call occupies the event-loop thread, preventing other tasks on that loop from making progress.

**13. How would you design concurrency for a RAG ingestion pipeline?**  
Use async I/O for document retrieval and embedding API calls, limit concurrent requests with a semaphore, set timeouts, retry appropriate transient failures, log outcomes, and use CPU workers only where profiling justifies them.

---

# Practical Exercises

1. Create 10 asynchronous tasks and measure their execution time against sequential execution.
2. Add a semaphore to limit active requests to two.
3. Add a timeout and handle timeout failures.
4. Implement retries with exponential backoff.
5. Use `httpx.AsyncClient` to fetch several independent API endpoints.
6. Build a small ingestion workflow that records successful and failed document IDs.
7. Compare asyncio, threading, and multiprocessing for a suitable I/O-bound and CPU-bound example.

---

# Module 05 — Final Revision Checklist

- [ ] Synchronous vs asynchronous
- [ ] Blocking vs non-blocking operations
- [ ] Threading fundamentals
- [ ] Multiprocessing fundamentals
- [ ] Asyncio fundamentals
- [ ] Coroutines and `await`
- [ ] Event loop internals
- [ ] Asyncio tasks and `gather`
- [ ] Asynchronous API calls
- [ ] Concurrency vs parallelism
- [ ] Production async Python for AI engineering

## The mental model to remember

- **Asyncio:** efficiently coordinates many I/O-bound tasks.
- **Threading:** helps overlap blocking I/O from synchronous libraries.
- **Multiprocessing:** can distribute CPU-bound Python work across processes.
- **Semaphore:** limits concurrent access.
- **Timeout:** bounds waiting time.
- **Retry with backoff:** handles appropriate temporary failures.
- **Logging:** makes application behavior observable.

The goal is not to use async everywhere. The goal is to choose the right execution model for the bottleneck in your application.
