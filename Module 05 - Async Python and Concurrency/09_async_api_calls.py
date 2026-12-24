import asyncio
import httpx


async def fetch_post(client, post_id):

    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    response = await client.get(url)

    response.raise_for_status()

    return response.json()


async def main():

    async with httpx.AsyncClient(timeout=10.0) as client:

        results = await asyncio.gather(
            fetch_post(client, 1),
            fetch_post(client, 2),
            fetch_post(client, 3)
        )

        for result in results:
            print(result["title"])


asyncio.run(main())