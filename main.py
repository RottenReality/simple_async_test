import asyncio
import random
import time


async def gpt_4_call():
    await asyncio.sleep(random.uniform(0.5, 2.5))
    return "GPT-4 response"


async def claude_3_call():
    await asyncio.sleep(random.uniform(0.5, 2.5))
    return "Claude-3 response"


async def local_llama_call():
    await asyncio.sleep(random.uniform(0.5, 2.5))
    return "Local LLaMA response"


async def run_simulation(simulation_id, name, call, semaphore, started_at):
    async with semaphore:
        elapsed = time.perf_counter() - started_at
        print(f"Simulation {simulation_id}: {name} started at +{elapsed:.2f}s")
        return await call()


async def main():
    semaphore = asyncio.Semaphore(2)
    started_at = time.perf_counter()
    model_calls = [
        ("GPT-4", gpt_4_call),
        ("Claude-3", claude_3_call),
        ("Local LLaMA", local_llama_call),
    ]
    simulations = [
        run_simulation(
            i,
            *model_calls[(i - 1) % len(model_calls)],
            semaphore,
            started_at,
        )
        for i in range(1, 11)
    ]

    try:
        async with asyncio.timeout(2.0):
            results = await asyncio.gather(*simulations)
        print(results)
    except TimeoutError:
        print("The 10-call operation timed out after 2 seconds.")


if __name__ == "__main__":
    asyncio.run(main())
