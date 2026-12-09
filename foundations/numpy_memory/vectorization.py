"""Experiment B: Python loops vs NumPy vectorization & temporary array trade-offs."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import numpy as np


def python_matmul(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    """Pure Python baseline matrix multiplication for Experiment B."""
    raise NotImplementedError("TODO(Stage1-ExpB): implement python_matmul")


def numpy_matmul(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """NumPy vectorized matrix multiplication for comparison against python_matmul."""
    raise NotImplementedError("TODO(Stage1-ExpB): implement numpy_matmul")
