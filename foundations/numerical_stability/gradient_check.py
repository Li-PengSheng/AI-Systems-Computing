"""Module 2 / Experiment A: Central finite-difference Gradient Check."""

from __future__ import annotations

from typing import TYPE_CHECKING, Callable

if TYPE_CHECKING:
    import numpy as np


def numerical_gradient(
    fn: Callable[[np.ndarray], float],
    x: np.ndarray,
    eps: float = 1e-5,
) -> np.ndarray:
    """Compute central finite-difference gradient (f(x+eps) - f(x-eps)) / (2*eps)."""
    raise NotImplementedError("TODO(Stage1-ExpA): implement numerical_gradient")
