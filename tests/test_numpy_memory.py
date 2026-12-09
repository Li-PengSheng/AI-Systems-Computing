"""Starter test suite for Experiment B (Module 5: NumPy Memory & Vectorization).

Unskip each test as you implement the corresponding module in
`foundations/numpy_memory/`.
"""

from __future__ import annotations

import unittest


class NumpyMemoryTests(unittest.TestCase):
    @unittest.skip("TODO(Stage1-ExpB): implement infer_broadcast_shape & unskip")
    def test_broadcasting_rules(self) -> None:
        pass

    @unittest.skip("TODO(Stage1-ExpB): implement inspect_memory_sharing & unskip")
    def test_view_vs_copy(self) -> None:
        pass

    @unittest.skip("TODO(Stage1-ExpB): implement stride helpers & unskip")
    def test_row_major_strides_and_offsets(self) -> None:
        pass


if __name__ == "__main__":
    unittest.main()
