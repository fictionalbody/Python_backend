import asyncio

lock1 = asyncio.Lock()
lock2 = asyncio.Lock()


async def task_a():
    print("A acquiring lock1...")
    async with lock1:
        await asyncio.sleep(0.1)
        print("A acquiring lock2...")
        async with lock2:
            print("A got both locks")


async def task_b():
    print("B acquiring lock2...")
    async with lock2:
        await asyncio.sleep(0.1)
        print("B acquiring lock1...")
        async with lock1:
            print("B got both locks")


async def main():
    await asyncio.gather(task_a(), task_b())


asyncio.run(main())
