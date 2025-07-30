import asyncio

import aiohttp

urls = [
    "https://www.healthunit.com/",
    "https://www.nytimes.com/interactive/2023/us/2023-year-in-graphics.html",
    "https://www.definatelywrongurl.com",
] * 6


async def fetch(session, url, i):
    async with session.get(url) as response:
        await response.text()
        print(f"Task {i} completed")


async def main():
    start = asyncio.get_event_loop().time()
    async with aiohttp.ClientSession() as session:
        async with asyncio.TaskGroup() as tg:
            for i, url in enumerate(urls):
                tg.create_task(fetch(session, url, i + 1))

    total = asyncio.get_event_loop().time() - start
    print(f"\nTotal time: {total}")


if __name__ == "__main__":
    asyncio.run(main())
