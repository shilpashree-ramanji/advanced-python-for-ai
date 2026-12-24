import logging

logger = logging.getLogger("rag_application")

logger.setLevel(logging.DEBUG)

console_handler = logging.StreamHandler()

formatter = logging.Formatter(
    "%(asctime)s | %(name)s | %(levelname)s | %(message)s"
)

console_handler.setFormatter(formatter)

logger.addHandler(console_handler)

logger.info("RAG application started")
logger.warning("Document has missing metadata")
logger.error("Embedding generation failed")


import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


def process_document(document_id: int, text: str):

    logger.info("Processing document_id=%s", document_id)

    if not text:
        logger.warning(
            "Empty document received: document_id=%s",
            document_id
        )
        return

    try:
        logger.info("Generating embeddings for document_id=%s", document_id)

        # Simulate embedding generation
        embedding = [0.12, 0.45, 0.78]

        logger.info(
            "Embedding generated successfully for document_id=%s",
            document_id
        )

        return embedding

    except Exception:
        logger.exception(
            "Document processing failed: document_id=%s",
            document_id
        )
        raise


process_document(101, "What is RAG?")
process_document(102, "")