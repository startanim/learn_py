"""Collect uplink status concurrently using simulated read-only device replies."""

import asyncio


async def collect(devices, limit=3, timeout=0.1):
    semaphore = asyncio.Semaphore(limit)

    async def probe(name, delay, up):
        async with semaphore:
            try:
                await asyncio.wait_for(asyncio.sleep(delay), timeout)
                return name, f"{up}/8 spine uplinks up"
            except asyncio.TimeoutError:
                return name, "Timed out · uplink state unknown"

    return dict(await asyncio.gather(
        *(probe(name, delay, up) for name, (delay, up) in devices.items())
    ))


if __name__ == "__main__":
    inventory = {f"leaf-{n:02}": (0.01, 8) for n in range(1, 9)}
    inventory["leaf-03"] = (0.2, 8)
    inventory["leaf-07"] = (0.01, 7)
    for name, status in asyncio.run(collect(inventory)).items():
        print(f"{name}: {status}")
