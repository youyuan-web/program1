import asyncio
import time
import random

async def call_api(name: str) -> str:
    delay = random.uniform(1, 3)
    await asyncio.sleep(delay)
    print(f"✅ {name} 完成（耗时 {delay:.1f}s）")
    return f"{name} 结果"

async def main():
    start = time.time()

    tasks = [call_api(f"API-{i}") for i in range(1, 6)]
    results = await asyncio.gather(*tasks)

    total = time.time() - start
    print(f"\n⏱️ 总耗时: {total:.1f}s")
    print(f"结果: {results}")

if __name__ == "__main__":
    asyncio.run(main())