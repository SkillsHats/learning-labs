"""Minimal Example SDK 2.0 retry implementation and offline smoke test."""

import argparse
import math
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from time import sleep
from typing import TypeVar

import yaml


Result = TypeVar("Result")


@dataclass(frozen=True)
class RetryPolicy:
    max_retries: int
    backoff_seconds: float = 0

    def __post_init__(self) -> None:
        if type(self.max_retries) is not int or self.max_retries < 0:
            raise ValueError("max_retries must be a non-negative integer")
        delay = self.backoff_seconds
        if type(delay) not in (int, float) or not math.isfinite(delay) or delay < 0:
            raise ValueError("backoff_seconds must be a finite, non-negative number")

    @classmethod
    def from_yaml(cls, path: Path) -> "RetryPolicy":
        config = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(config, dict):
            raise ValueError("retry config must be a YAML mapping")
        if "retry_count" in config:
            raise ValueError("SDK 2.0 uses max_retries in place of retry_count")
        return cls(**config)

    def execute(self, operation: Callable[[], Result]) -> Result:
        retries_left = self.max_retries
        while True:
            try:
                return operation()
            except TimeoutError:
                if retries_left == 0:
                    raise
                retries_left -= 1
                sleep(self.backoff_seconds)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    args = parser.parse_args()

    attempts = 0

    def read_status() -> str:
        nonlocal attempts
        attempts += 1
        if attempts <= 2:
            raise TimeoutError("simulated read timeout")
        return "status read succeeded"

    try:
        result = RetryPolicy.from_yaml(args.config).execute(read_status)
    except (OSError, TypeError, ValueError, TimeoutError, yaml.YAMLError) as exc:
        parser.exit(1, f"{exc}\n")
    print(f"{result} on attempt {attempts}")


if __name__ == "__main__":
    main()
