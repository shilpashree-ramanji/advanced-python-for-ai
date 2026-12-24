import asyncio


async def fetch_document(document_id):

    print(f"Starting document {document_id}")

    await asyncio.sleep(2)

    print(f"Document {document_id} completed")


async def main():

    print("Application started")

    task1 = asyncio.create_task(fetch_document(1))
    task2 = asyncio.create_task(fetch_document(2))
    task3 = asyncio.create_task(fetch_document(3))

    await task1
    await task2
    await task3

    print("Application completed")


asyncio.run(main())