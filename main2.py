import asyncio
import time


async def timer(name, sec):
    await asyncio.sleep(sec)
    print(f"{name} готово")


async def main2():
    start = time.time()
    await timer("Таймер 1", 1)
    await timer("Таймер 2", 2)
    await timer("Таймер 3", 3)
    print("Время:", round(time.time() - start, 2))


asyncio.run(main2())