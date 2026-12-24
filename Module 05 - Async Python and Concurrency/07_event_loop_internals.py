import asyncio


async def fetch_data(name, delay):

    print(f"{name}: Started")

    await asyncio.sleep(delay)

    print(f"{name}: Completed after {delay} seconds")


async def main():

    print("Main started")

    task1 = asyncio.create_task(fetch_data("Task A", 3))
    task2 = asyncio.create_task(fetch_data("Task B", 2))
    task3 = asyncio.create_task(fetch_data("Task C", 1))

    await task1
    await task2
    await task3

    print("Main completed")


asyncio.run(main())