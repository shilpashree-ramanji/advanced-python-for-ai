import asyncio


async def fetch_document(document_id):

    print(f"Fetching document {document_id}")

    await asyncio.sleep(2)

    return f"Document {document_id} content"


async def main():

    results = await asyncio.gather(
        fetch_document(1),
        fetch_document(2),
        fetch_document(3)
    )

    print("Results:")

    for result in results:
        print(result)


asyncio.run(main())