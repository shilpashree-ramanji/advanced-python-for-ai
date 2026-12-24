import multiprocessing
import os


def process_document(document_id):
    result = sum(i * i for i in range(5_000_000))

    print(
        f"Document {document_id} processed "
        f"by process {os.getpid()}"
    )

    return result


if __name__ == "__main__":

    with multiprocessing.Pool(processes=3) as pool:
        results = pool.map(
            process_document,
            [1, 2, 3]
        )

    print("All documents processed")


    import asyncio


async def process_document(document_id):
    print(f"Started document {document_id}")

    await asyncio.sleep(2)

    print(f"Completed document {document_id}")


async def main():
    await asyncio.gather(
        process_document(1),
        process_document(2),
        process_document(3)
    )


asyncio.run(main())
