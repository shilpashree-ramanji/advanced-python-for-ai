# Synchronous examples

import time

def fetch_document(doc_id):
    print(f"Fteching the document : {doc_id}....")
    time.sleep(2)
    print(f"Document {doc_id} Fethced...!!!")

start = time.time()

fetch_document(1)
fetch_document(2)
fetch_document(3)

end = time.time()

print(f"Total time: ", round(end - start, 2), "seconds")

# Asynchronous example

import asyncio
import time

async def fetch_document(doc_id):
    print(f"Document fetch started .... {doc_id}")
    
    await asyncio.sleep(3)

    print(f"DOcument fetch end ...{doc_id}...!!")

async def main():

    start = time.time()

    await asyncio.gather(
        fetch_document(111),
        fetch_document(222),
        fetch_document(333)
    )

    end = time.time()

    print("Total time: ", round(end - start, 2), "seconds")

asyncio.run(main())