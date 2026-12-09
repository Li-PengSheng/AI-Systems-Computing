#!/usr/bin/env python3
"""Run Module 0 toolchain validation smoke benchmarks (C++ + Python).

Saves raw JSON and CSV artifacts into `reports/stage-1/raw/`.
"""

from __future__ import annotations

import argparse
import array
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from foundations.common.bench import (  # noqa: E402
    BenchmarkConfig,
    run_benchmark,
    save_results_csv,
    save_results_json,
)


def run_python_smoke(size: int, warmup: int, repeats: int) -> list:
    data = array.array("f", [float(i % 1024) * 0.25 for i in range(size)])
    expected = sum(data)

    null_cfg = BenchmarkConfig(
        name="py_null_load",
        dtype="none",
        shape=(),
        warmup_runs=warmup,
        measured_runs=repeats,
        notes="Empty callable timing overhead baseline",
    )
    null_res = run_benchmark(null_cfg, lambda: 1.0)

    sum_cfg = BenchmarkConfig(
        name="py_min_array_sum",
        dtype="float32_array",
        shape=(size,),
        warmup_runs=warmup,
        measured_runs=repeats,
        notes="Stdlib array.array('f') sum baseline",
    )

    def check(val: float) -> None:
        if abs(val - expected) > 1e-3:
            raise AssertionError(f"Checksum mismatch: got {val}, expected {expected}")

    sum_res = run_benchmark(sum_cfg, lambda: float(sum(data)), verify_fn=check)
    return [null_res, sum_res]


def run_cpp_smoke(cpp_bin: Path, size: int, warmup: int, repeats: int, out_json: Path) -> list[dict]:
    if not cpp_bin.exists():
        raise FileNotFoundError(
            f"C++ benchmark binary not found at {cpp_bin}. Run `make build-release` first."
        )
    out_json.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        str(cpp_bin),
        "--size",
        str(size),
        "--warmup",
        str(warmup),
        "--repeats",
        str(repeats),
        "--json-out",
        str(out_json),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    return json.loads(out_json.read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Stage 1 Module 0 smoke benchmark runner")
    parser.add_argument("--size", type=int, default=262144, help="Array element count (default: 262144)")
    parser.add_argument("--warmup", type=int, default=3, help="Warm-up runs (default: 3)")
    parser.add_argument("--repeats", type=int, default=10, help="Measured runs (default: 10)")
    parser.add_argument(
        "--cpp-bin",
        type=Path,
        default=ROOT / "build" / "release" / "foundations" / "cpp_cache" / "bench_smoke",
        help="Path to Release bench_smoke executable",
    )
    args = parser.parse_args()

    raw_dir = ROOT / "reports" / "stage-1" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    py_results = run_python_smoke(args.size, args.warmup, args.repeats)
    py_json = raw_dir / "smoke_python.json"
    py_csv = raw_dir / "smoke_python.csv"
    save_results_json(py_results, py_json)
    save_results_csv(py_results, py_csv)

    cpp_json = raw_dir / "smoke_cpp.json"
    cpp_results = run_cpp_smoke(args.cpp_bin, args.size, args.warmup, args.repeats, cpp_json)

    print("=== Module 0 Smoke Benchmark Summary ===")
    for r in py_results:
        print(
            f"[Python] {r.config.name:20s} | n={r.config.shape} | "
            f"median={r.stats.median_ns / 1e3:10.2f} us | p95={r.stats.p95_ns / 1e3:10.2f} us | "
            f"checksum={r.checksum:.1f}"
        )
    for r in cpp_results:
        st = r["stats"]
        print(
            f"[C++   ] {r['name']:20s} | size={r['size']} | "
            f"median={st['median_ns'] / 1e3:10.2f} us | p95={st['p95_ns'] / 1e3:10.2f} us | "
            f"checksum={r['checksum']:.1f} | mode={r['build_mode']}"
        )
    print(f"\nRaw files saved under: {raw_dir}")


if __name__ == "__main__":
    main()
