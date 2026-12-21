def log_execution(level):

    #layer 2: ACtual decorator
    def decorator(func):

        #layer 3 : wrapper
        def wrapper(*args, **kwargs):
            print(f"[{level}] Completed {func.__name__}")

            result = func(*args, **kwargs)

            print(f"[{level}] Completed {func.__name__}")

            return result

        return wrapper

    return decorator

# Apply decorator with INFO Condifguration
@log_execution("INFO")

def load_document(document_name):
    print(f"Loading the document : {document_name}")
    return "Loaded Successfully....!!"

# Apply decorator with DEBUG Configurations
@log_execution("DBEUG")
def generate_embeddings(text):
    print(f"Generating embeddings for: {text}")
    return "Embeddings Generated...!!!"

result1 = load_document("Invoice.pdf")
print("Result: ", result1)

result2 = generate_embeddings("Shilpa is an AI engineer")
print("Result : ", result2)