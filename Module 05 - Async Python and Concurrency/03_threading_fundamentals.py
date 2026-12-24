# Sequential threding..

import time

def download_document(doc_id):
    print(f"Downloading the document  {doc_id}....")
    time.sleep(2)
    print(f"Document {doc_id} downloaded..")

start = time.time()

# download_document(1)
# download_document(2)
# download_document(3)

# print("Total time : ", round(time.time() - start,2))

# Creating th threads..

import threading
import time

def download_document(doc_id):
    print(f"Downloading the document  {doc_id}....")
    time.sleep(2)
    print(f"Document {doc_id} downloaded..")

start = time.time()

thread1 = threading.Thread(
    target = download_document,
    args = (1,)
)

thread2 = threading.Thread(
    target = download_document,
    args = (2, )
)

thread3 = threading.Thread(
    target = download_document,
    args = (3, )
)

thread1.start()
thread2.start()
thread3.start()

thread1.join()
thread2.join()
thread3.join()

print("Total time : ", round(time.time() - start, 2))