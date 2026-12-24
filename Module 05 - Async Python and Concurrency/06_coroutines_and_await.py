import asyncio


async def fetch_document():

    print("Step 1: Starting download")

    await asyncio.sleep(2)

    print("Step 2: Download completed")


async def main():
    await fetch_document()


asyncio.run(main())