class EmbeddingSession:

    def __enter__(self):
        print("Initializing embedding session...")
        print("Loading embedding model...")
        return self

    def generate_embedding(self, text):
        print(f"Generating embedding for: {text}")
        return [0.21, 0.45, 0.67]

    def __exit__(self, exc_type, exc_value, traceback):
        print("Releasing embedding resources...")

        if exc_type is not None:
            print("An error occurred:", exc_value)

        return False


# Using our custom context manager

with EmbeddingSession() as session:

    embedding = session.generate_embedding(
        "Python is used in AI Engineering"
    )

    print("Generated embedding:", embedding)

print("Session completed.")