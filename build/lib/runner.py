import asyncio
from BenchmarkConfig import BenchmarkConfig
from time import perf_counter


def run_benchmark(config):
    return asyncio.run(run(config))


async def run(config: BenchmarkConfig):
    sem = asyncio.Semaphore(config.concurrency)
    tasks = [asyncio.create_task(task(config.command, sem)) for _ in range(config.runs)]
    results = await asyncio.gather(*tasks)
    return results


async def task(command, sem):
    async with sem:
        start = perf_counter()
        process = await asyncio.create_subprocess_exec(*command)
        await process.wait()
        end = perf_counter()
        duration = end - start
        return duration
