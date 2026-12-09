"""Experiment A: Naive vs Stable Softmax (Module 4)."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import numpy as np


def naive_softmax(x: np.ndarray, axis: int = -1) -> np.ndarray:
    """Compute naive softmax exp(x) / sum(exp(x)) to observe overflow/underflow."""
    raise NotImplementedError("TODO(Stage1-ExpA): implement naive_softmax")


def stable_softmax(x: np.ndarray, axis: int = -1) -> np.ndarray:
    """Compute numerically stable softmax by subtracting max(x) along `axis`."""
    raise NotImplementedError("TODO(Stage1-ExpA): implement stable_softmax")
