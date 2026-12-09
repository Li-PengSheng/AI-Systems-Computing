"""Unified benchmark config, runner, statistics, and raw data export for Stage 1."""

from __future__ import annotations

import csv
import json
import math
import platform
import subprocess
import time
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable


@dataclass(frozen=True)
class BenchmarkConfig:
    """Unified configuration record required by Stage 1 Module 0."""

    name: str
    dtype: str = "float32"
    shape: tuple[int, ...] = ()
    warmup_runs: int = 3
    measured_runs: int = 10
    seed: int = 42
    notes: str = ""

    def validate(self) -> None:
        if not self.name:
            raise ValueError("BenchmarkConfig.name must not be empty")
        if self.warmup_runs < 0:
            raise ValueError("warmup_runs must be >= 0")
        if self.measured_runs <= 0:
            raise ValueError("measured_runs must be > 0")


@dataclass(frozen=True)
class BenchmarkStats:
    count: int
    min_ns: float
    median_ns: float
    mean_ns: float
    p95_ns: float
    max_ns: float
    stddev_ns: float


@dataclass
class BenchmarkResult:
    config: BenchmarkConfig
    samples_ns: list[float]
    stats: BenchmarkStats
    checksum: float
    timestamp_utc: str
    git_commit: str
    python_version: str
    extra: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "config": asdict(self.config),
            "stats": asdict(self.stats),
            "samples_ns": self.samples_ns,
            "checksum": self.checksum,
            "timestamp_utc": self.timestamp_utc,
            "git_commit": self.git_commit,
            "python_version": self.python_version,
            "extra": self.extra,
        }


def get_git_commit() -> str:
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"],
            stderr=subprocess.DEVNULL,
            text=True,
        )
        return out.strip() or "unknown"
    except Exception:
        return "unknown"


def compute_stats(samples_ns: list[float]) -> BenchmarkStats:
    if not samples_ns:
        raise ValueError("samples_ns must not be empty")
    ordered = sorted(float(x) for x in samples_ns)
    n = len(ordered)
    mid = n // 2
    median = ordered[mid] if n % 2 == 1 else 0.5 * (ordered[mid - 1] + ordered[mid])
    mean = sum(ordered) / n
    p95_idx = min(max(math.ceil(0.95 * n) - 1, 0), n - 1)
    if n > 1:
        var = sum((x - mean) ** 2 for x in ordered) / (n - 1)
        stddev = math.sqrt(var)
    else:
        stddev = 0.0
    return BenchmarkStats(
        count=n,
        min_ns=ordered[0],
        median_ns=median,
        mean_ns=mean,
        p95_ns=ordered[p95_idx],
        max_ns=ordered[-1],
        stddev_ns=stddev,
    )


def run_benchmark(
    config: BenchmarkConfig,
    fn: Callable[[], float],
    *,
    verify_fn: Callable[[float], None] | None = None,
    extra: dict[str, Any] | None = None,
) -> BenchmarkResult:
    """Run warm-up and repeated measurements using time.perf_counter_ns().

    `fn()` should return a numeric checksum/observable value so correctness can
    be verified before timing conclusions are recorded.
    """
    config.validate()

    last_checksum = 0.0
    for _ in range(config.warmup_runs):
        last_checksum = float(fn())
        if verify_fn is not None:
            verify_fn(last_checksum)

    samples_ns: list[float] = []
    for _ in range(config.measured_runs):
        t0 = time.perf_counter_ns()
        checksum = float(fn())
        t1 = time.perf_counter_ns()
        if verify_fn is not None:
            verify_fn(checksum)
        last_checksum = checksum
        samples_ns.append(float(t1 - t0))

    return BenchmarkResult(
        config=config,
        samples_ns=samples_ns,
        stats=compute_stats(samples_ns),
        checksum=last_checksum,
        timestamp_utc=datetime.now(timezone.utc).isoformat(),
        git_commit=get_git_commit(),
        python_version=platform.python_version(),
        extra=dict(extra or {}),
    )


def save_results_json(results: list[BenchmarkResult], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = [r.to_dict() for r in results]
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def save_results_csv(results: list[BenchmarkResult], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "name",
        "dtype",
        "shape",
        "warmup_runs",
        "measured_runs",
        "min_ns",
        "median_ns",
        "mean_ns",
        "p95_ns",
        "max_ns",
        "stddev_ns",
        "checksum",
        "git_commit",
        "timestamp_utc",
    ]
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for r in results:
            writer.writerow(
                {
                    "name": r.config.name,
                    "dtype": r.config.dtype,
                    "shape": "x".join(str(d) for d in r.config.shape),
                    "warmup_runs": r.config.warmup_runs,
                    "measured_runs": r.config.measured_runs,
                    "min_ns": f"{r.stats.min_ns:.2f}",
                    "median_ns": f"{r.stats.median_ns:.2f}",
                    "mean_ns": f"{r.stats.mean_ns:.2f}",
                    "p95_ns": f"{r.stats.p95_ns:.2f}",
                    "max_ns": f"{r.stats.max_ns:.2f}",
                    "stddev_ns": f"{r.stats.stddev_ns:.2f}",
                    "checksum": repr(r.checksum),
                    "git_commit": r.git_commit,
                    "timestamp_utc": r.timestamp_utc,
                }
            )
