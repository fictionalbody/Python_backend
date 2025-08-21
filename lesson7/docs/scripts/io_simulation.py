import asyncio

import aiohttp

urls = [
    "https://www.healthunit.com/",
    "https://www.nytimes.com/interactive/2023/us/2023-year-in-graphics.html",
] * 6

event_loop = asyncio.get_event_loop()


async def fetch(session, url):
    start = event_loop.time()
    async with session.get(url) as response:
        await response.text()
        end = event_loop.time()
        return url, end - start


async def main():
    async with aiohttp.ClientSession() as session:
        global_start = event_loop.time()
        tasks = [fetch(session, url) for url in urls]

        results = await asyncio.gather(*tasks)
        global_time = event_loop.time() - global_start

    print(f"Total time: {global_time}", end="\n\n")
    for i, (_, dur) in enumerate(results, 1):
        print(f"Task {i}: {dur:.2f} sec")


if __name__ == "__main__":
    asyncio.run(main())
