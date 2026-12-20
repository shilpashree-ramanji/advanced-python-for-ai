status = "Global Status"

def process_request():
    status = "Local Status"
    print("Inside function:", status)

process_request()

print("Outside function:", status)

counter = 0

def increment():
    global counter
    counter += 1

increment()
increment()

print("Counter:", counter)

def create_retry_counter():
    retries = 0

    def retry():
        nonlocal retries
        retries += 1
        return retries

    return retry


retry_function = create_retry_counter()

print(retry_function())
print(retry_function())
print(retry_function())