from dataclasses import dataclass


@dataclass
class BenchmarkConfig:
    command: list[str]
    runs: int = 10
    concurrency: int = 5
    timeout: float | None = None
    output: str | None = None
    fail_fast: bool = False

    def __str__(self):
        return f""" 
        command : {self.command},
        runs : {self.runs},
        concurrency : {self.concurrency},
        timeout : {self.timeout},
        output : {self.output},
        fail fast : {self.fail_fast},
        """
