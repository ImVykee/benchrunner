import argparse
from runner import run_benchmark
from BenchmarkConfig import BenchmarkConfig


def main():
    print("running benchmark")
    config: BenchmarkConfig = parse_args()
    results = run_benchmark(config)
    total_time = 0
    for time in results:
        total_time += time
    average_time = total_time / len(results)
    print(f"""
    average time : {average_time},
    total : {total_time}""")


def parse_args() -> BenchmarkConfig:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", nargs="+")
    parser.add_argument("--runs", type=int, default=10)
    parser.add_argument("--concurrency", type=int, default=5)
    parser.add_argument("--timeout", type=float, default=None)
    parser.add_argument("--output", default=None)
    parser.add_argument("--fail_fast", action="store_true")
    args = parser.parse_args()
    return BenchmarkConfig(
        command=args.command,
        runs=args.runs,
        concurrency=args.concurrency,
        timeout=args.timeout,
        output=args.output,
        fail_fast=args.fail_fast,
    )


if __name__ == "__main__":
    main()
