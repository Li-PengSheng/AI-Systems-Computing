"""Experiment A: Naive vs branch-stable Sigmoid (Module 4)."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import numpy as np


def naive_sigmoid(x: np.ndarray) -> np.ndarray:
    """Compute 1 / (1 + exp(-x)) to observe overflow for large negative inputs."""
    raise NotImplementedError("TODO(Stage1-ExpA): implement naive_sigmoid")


def stable_sigmoid(x: np.ndarray) -> np.ndarray:
    """Compute branch-stable sigmoid avoiding exp overflow for x >= 0 and x < 0."""
    raise NotImplementedError("TODO(Stage1-ExpA): implement stable_sigmoid")
