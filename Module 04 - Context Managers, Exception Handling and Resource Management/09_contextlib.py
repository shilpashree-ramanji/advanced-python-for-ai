from contextlib import contextmanager


@contextmanager
def embedding_session():

    print("Loading embedding model...")

    model = {
        "name": "sentence-transformer",
        "status": "ready"
    }

    try:
        yield model

    finally:
        print("Releasing embedding model...")


with embedding_session() as model:

    print("Model:", model["name"])
    print("Status:", model["status"])