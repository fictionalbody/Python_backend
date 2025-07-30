import asyncio
import time

import aiohttp

from imgs_urls import IMGS_URLS


async def fetch(session, url):
    start = time.time()
    async with session.get(url):
        end = time.time()
        totalTime = end - start
        print(url, totalTime)
        return url, totalTime


async def main():
    async with aiohttp.ClientSession() as session:
        tasks = [fetch(session, url) for url in IMGS_URLS]
        await asyncio.gather(*tasks)


if __name__ == "__main__":
    global_start = time.time()
    asyncio.run(main())
    global_time = time.time() - global_start
    print(f"Total time: {global_time}")
