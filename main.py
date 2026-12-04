import asyncio
import time

async def timer (name, sec):
    await asyncio.sleep(sec)
    print(f"{name} готово")

async def main ():
    start = time.time()
    print(time.time() - start)

asyncio.run(main())


