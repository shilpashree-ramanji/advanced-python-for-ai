import logging
from contextlib import contextmanager


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# Custom exception
class DocumentProcessingError(Exception):
    pass


# Context manager
@contextmanager
def document_session(document_name):

    logger.info("Starting document session: %s", document_name)

    try:
        yield
    finally:
        logger.info("Closing document session: %s", document_name)


# Document processing function
def process_document(document_name):

    try:
        with document_session(document_name):

            logger.info("Reading document...")

            with open(document_name, "r") as file:
                content = file.read()

            if not content.strip():
                raise DocumentProcessingError(
                    "Document is empty"
                )

            logger.info("Generating document metadata...")

            metadata = {
                "document_name": document_name,
                "character_count": len(content),
                "status": "processed"
            }

            return metadata

    except FileNotFoundError as error:
        logger.exception("Document not found")
        raise DocumentProcessingError(
            "Unable to locate document"
        ) from error

    except DocumentProcessingError:
        logger.exception("Document processing failed")
        raise

    except OSError as error:
        logger.exception("File operation failed")
        raise DocumentProcessingError(
            "Document could not be read"
        ) from error


# Execute
try:

    result = process_document("ai_document.txt")

    print("\nProcessing Result:")
    print(result)

except DocumentProcessingError as error:

    print("\nApplication Error:", error)