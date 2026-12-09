"""Experiment B: Byte strides, C/F order, and non-contiguous traversal (Module 5)."""

from __future__ import annotations


def compute_row_major_strides(shape: tuple[int, ...], itemsize: int) -> tuple[int, ...]:
    """Compute C-order byte strides from shape and element itemsize."""
    raise NotImplementedError("TODO(Stage1-ExpB): implement compute_row_major_strides")


def byte_offset(indices: tuple[int, ...], strides: tuple[int, ...]) -> int:
    """Compute byte offset sum(i * s for i, s in zip(indices, strides))."""
    raise NotImplementedError("TODO(Stage1-ExpB): implement byte_offset")
