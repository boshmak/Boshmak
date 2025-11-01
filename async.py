import asyncio


async def boil():
    print("чайник включен")
    await asyncio.sleep(5)
    print("вода закипела")

async def do_sandwich():
    for i in range(2):
        print("бутер готов", i+1)
        await asyncio.sleep(3)

async def main():
    await asyncio.gather(boil(),do_sandwich())

asyncio.run(main())