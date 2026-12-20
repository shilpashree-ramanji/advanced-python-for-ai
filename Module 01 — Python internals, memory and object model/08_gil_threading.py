import time
import threading
import time


def fetch_data(name):
    print(f"{name} started")
    time.sleep(2)
    print(f"{name} completed")

start = time.perf_counter()

fetch_data("API 1")
fetch_data("API 2")
fetch_data("API 3")

print("Total time:", time.perf_counter() - start)

def fetch_data(name):
    print(f"{name} started")
    time.sleep(2)
    print(f"{name} completed")

start = time.perf_counter()

threads = []

for i in range(3):
    thread = threading.Thread(
        target=fetch_data,
        args=(f"API {i + 1}",)
    )
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("Total time:", time.perf_counter() - start)