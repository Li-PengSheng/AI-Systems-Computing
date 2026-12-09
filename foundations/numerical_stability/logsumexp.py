"""Experiment A: Naive vs Stable Log-Sum-Exp (Module 4)."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import numpy as np


def naive_logsumexp(x: np.ndarray, axis: int = -1, keepdims: bool = False) -> np.ndarray:
    """Compute naive log(sum(exp(x))) to observe overflow/underflow."""
    raise NotImplementedError("TODO(Stage1-ExpA): implement naive_logsumexp")


def stable_logsumexp(x: np.ndarray, axis: int = -1, keepdims: bool = False) -> np.ndarray:
    """Compute stable Log-Sum-Exp using max-shift identity."""
    raise NotImplementedError("TODO(Stage1-ExpA): implement stable_logsumexp")
