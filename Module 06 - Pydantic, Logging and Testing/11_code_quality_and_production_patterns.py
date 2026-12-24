import logging

logger = logging.getLogger(__name__)


def generate_embedding(text, embedding_client):

    try:
        return embedding_client.embed(text)

    except TimeoutError:
        logger.exception("Embedding API timed out")
        raise

    except Exception:
        logger.exception("Unexpected embedding generation failure")
        raise