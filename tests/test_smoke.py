"""Module 0 toolchain smoke tests for Python benchmark harness and module layout."""

from __future__ import annotations

import array
import json
import tempfile
import unittest
from pathlib import Path

from foundations.common.bench import (
    BenchmarkConfig,
    compute_stats,
    run_benchmark,
    save_results_csv,
    save_results_json,
)


class SmokeTest(unittest.TestCase):
    def test_compute_stats(self) -> None:
        stats = compute_stats([50.0, 10.0, 30.0, 20.0, 40.0])
        self.assertEqual(stats.count, 5)
        self.assertEqual(stats.min_ns, 10.0)
        self.assertEqual(stats.median_ns, 30.0)
        self.assertEqual(stats.mean_ns, 30.0)
        self.assertEqual(stats.max_ns, 50.0)

    def test_run_benchmark_and_export(self) -> None:
        buf = array.array("f", [float(i % 100) for i in range(1000)])
        expected = sum(buf)

        cfg = BenchmarkConfig(
            name="py_smoke_array_sum",
            dtype="float32",
            shape=(len(buf),),
            warmup_runs=2,
            measured_runs=5,
        )

        def check_sum(val: float) -> None:
            self.assertAlmostEqual(val, expected, places=5)

        res = run_benchmark(cfg, lambda: float(sum(buf)), verify_fn=check_sum)
        self.assertEqual(len(res.samples_ns), 5)
        self.assertAlmostEqual(res.checksum, expected, places=5)

        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            json_path = tmp / "smoke.json"
            csv_path = tmp / "smoke.csv"
            save_results_json([res], json_path)
            save_results_csv([res], csv_path)

            loaded = json.loads(json_path.read_text(encoding="utf-8"))
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0]["config"]["name"], "py_smoke_array_sum")
            self.assertTrue(csv_path.exists())


if __name__ == "__main__":
    unittest.main()
