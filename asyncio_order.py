import asyncio


async def prepare_order(table_number, time_to_prepare):
    print(f"โต๊ะ {table_number} กำลังเตรียมอาหาร...")
    await asyncio.sleep(time_to_prepare)
    print(f"โต๊ะ {table_number} เสร็จแล้ว!")


async def main():
    tasks = [
        prepare_order(1, 3),
        prepare_order(2, 2),
        prepare_order(3, 4),
        prepare_order(4, 1),
        prepare_order(5, 2),
    ]

    await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())
