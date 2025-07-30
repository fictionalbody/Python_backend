import asyncio
import time

import aiohttp

urls = [
    "https://www.healthunit.com/",
    "https://www.nytimes.com/interactive/2023/us/2023-year-in-graphics.html"
] * 6


async def make_request(session, url):
    async with session.get(url) as response:
        status = response.status
        print(f"Request to {url} status: {status}")


async def main():
    async with aiohttp.ClientSession() as session:
        tasks = []
        for url in urls:
            tasks.append(make_request(session, url))
        await asyncio.gather(*tasks)


if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    start_time = time.time()
    loop.run_until_complete(main())

    end_time = time.time()
    total_time = end_time - start_time

    print(
        f"Total execution time for iterations with asyncio: {total_time:.2f} seconds."
    )
