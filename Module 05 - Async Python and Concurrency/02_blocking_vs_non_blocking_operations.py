# Blocking Operations

import time

def fetch_llm_response():
    print("Calling an LLM API...")
    time.sleep(5)
    print("LLM Response received....")

def process_another_request():
    print("Processing another requests ....!")

# fetch_llm_response()
# process_another_request()


# Non-Blocking Operations

import asyncio

async def fetch_llm_respone():
    print("Fetching the document...")

    await asyncio.sleep(10)

    print("Fetching Docuent is completed....")

async def process_another_request():
    print("Processing another request...")

    await asyncio.sleep(5)

    print("Processing another request is completed....")

async def main():

    await asyncio.gather(
        fetch_llm_respone(),
        process_another_request()
    )

asyncio.run(main())