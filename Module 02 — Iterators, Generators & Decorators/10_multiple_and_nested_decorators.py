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

        end = time.perf_counter()

        print(f"[TIME] {func.__name__} took {end - start:.2f} seconds")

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