
import asyncio
import logging
import random
import time
from dataclasses import dataclass
from typing import Optional


# ============================================================
# 1. LOGGING CONFIGURATION
# ============================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("rag_ingestion")


# ============================================================
# 2. CONFIGURATION
# ============================================================

MAX_CONCURRENT_REQUESTS = 3
MAX_RETRIES = 3
REQUEST_TIMEOUT = 3

semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)


# ============================================================
# 3. CUSTOM EXCEPTIONS
# ============================================================

class EmbeddingAPIError(Exception):
    """Base exception for embedding API failures."""
    pass


class TransientAPIError(EmbeddingAPIError):
    """Temporary API failure that may succeed on retry."""
    pass


class PermanentAPIError(EmbeddingAPIError):
    """Non-retryable API failure."""
    pass


class EmbeddingTimeoutError(EmbeddingAPIError):
    """Embedding request exceeded its timeout."""
    pass


# ============================================================
# 4. DOCUMENT DATA MODEL
# ============================================================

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


# ============================================================
# 5. SIMULATED EMBEDDING API
# ============================================================

async def call_embedding_api(document: Document) -> list[float]:

    logger.info(
        "Calling embedding API for document %s",
        document.document_id
    )

    # Simulate network latency
    delay = random.uniform(0.5, 2.0)

    await asyncio.sleep(delay)

    # Simulate occasional transient failures
    if random.random() < 0.20:
        raise TransientAPIError(
            f"Temporary API failure for document {document.document_id}"
        )

    # Simulate successful embedding generation
    embedding = [
        round(random.uniform(0, 1), 4)
        for _ in range(5)
    ]

    return embedding


# ============================================================
# 6. RETRY MECHANISM WITH EXPONENTIAL BACKOFF
# ============================================================

async def generate_embedding(
    document: Document
) -> list[float]:

    for attempt in range(1, MAX_RETRIES + 1):

        try:

            logger.info(
                "Document %s | Attempt %s",
                document.document_id,
                attempt
            )

            embedding = await asyncio.wait_for(
                call_embedding_api(document),
                timeout=REQUEST_TIMEOUT
            )

            logger.info(
                "Embedding generated for document %s",
                document.document_id
            )

            return embedding

        except asyncio.TimeoutError as error:

            logger.warning(
                "Timeout for document %s",
                document.document_id
            )

            if attempt == MAX_RETRIES:
                raise EmbeddingTimeoutError(
                    f"Document {document.document_id} timed out"
                ) from error

        except TransientAPIError as error:

            logger.warning(
                "Transient failure for document %s: %s",
                document.document_id,
                error
            )

            if attempt == MAX_RETRIES:
                raise

        # Exponential backoff
        if attempt < MAX_RETRIES:

            delay = 2 ** (attempt - 1)

            logger.info(
                "Retrying document %s after %s seconds",
                document.document_id,
                delay
            )

            await asyncio.sleep(delay)

    raise EmbeddingAPIError(
        f"Embedding generation failed for document {document.document_id}"
    )


# ============================================================
# 7. DOCUMENT PROCESSING WITH CONCURRENCY CONTROL
# ============================================================

async def process_document(
    document: Document
) -> ProcessingResult:

    logger.info(
        "Waiting for embedding slot | Document %s",
        document.document_id
    )

    try:

        # Limit simultaneous embedding requests
        async with semaphore:

            logger.info(
                "Processing document %s",
                document.document_id
            )

            embedding = await generate_embedding(document)

            return ProcessingResult(
                document_id=document.document_id,
                status="SUCCESS",
                embedding=embedding
            )

    except EmbeddingAPIError as error:

        logger.error(
            "Document %s failed: %s",
            document.document_id,
            error
        )

        return ProcessingResult(
            document_id=document.document_id,
            status="FAILED",
            error=str(error)
        )

    except Exception as error:

        logger.exception(
            "Unexpected error for document %s",
            document.document_id
        )

        return ProcessingResult(
            document_id=document.document_id,
            status="FAILED",
            error=str(error)
        )


# ============================================================
# 8. ASYNCHRONOUS DOCUMENT INGESTION PIPELINE
# ============================================================

async def run_ingestion_pipeline():

    documents = [
        Document(
            document_id=i,
            content=f"This is sample document content {i}"
        )
        for i in range(1, 11)
    ]

    logger.info("Starting document ingestion pipeline")

    start_time = time.perf_counter()

    # Create and schedule tasks
    tasks = [
        asyncio.create_task(process_document(document))
        for document in documents
    ]

    # Wait for all document processing tasks
    results = await asyncio.gather(*tasks)

    execution_time = time.perf_counter() - start_time

    return results, execution_time


# ============================================================
# 9. PIPELINE EXECUTION AND SUMMARY
# ============================================================

async def main():

    results, execution_time = await run_ingestion_pipeline()

    successful_documents = [
        result for result in results
        if result.status == "SUCCESS"
    ]

    failed_documents = [
        result for result in results
        if result.status == "FAILED"
    ]

    print("\n" + "=" * 55)
    print("DOCUMENT INGESTION SUMMARY")
    print("=" * 55)

    print("Total documents:", len(results))

    print("Successful:", len(successful_documents))

    print("Failed:", len(failed_documents))

    print("Execution time:", round(execution_time, 2), "seconds")

    print("\nSUCCESSFUL DOCUMENTS")

    for result in successful_documents:

        print(
            f"Document {result.document_id} | "
            f"Embedding: {result.embedding}"
        )

    print("\nFAILED DOCUMENTS")

    for result in failed_documents:

        print(
            f"Document {result.document_id} | "
            f"Error: {result.error}"
        )

    print("\nPipeline execution completed.")


# ============================================================
# 10. APPLICATION ENTRY POINT
# ============================================================

if __name__ == "__main__":

    asyncio.run(main())
