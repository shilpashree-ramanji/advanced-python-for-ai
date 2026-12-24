
class DocumentManager:

    def __enter__(self):
        print("Opening document...")
        return self

    def process(self):
        print("Processing document...")
        print("Extracting text...")
        print("Generating document metadata...")

    def __exit__(self, exc_type, exc_value, traceback):
        print("Closing document...")

        if exc_type is not None:
            print("An exception occurred:", exc_value)

        return False


# Using the context manager

with DocumentManager() as document:
    document.process()

print("Program completed")
