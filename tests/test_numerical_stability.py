"""Starter test suite for Experiment A (Module 4: Numerical Stability).

Unskip each test as you implement the corresponding module in
`foundations/numerical_stability/`.
"""

from __future__ import annotations

import unittest


class NumericalStabilityTests(unittest.TestCase):
    @unittest.skip("TODO(Stage1-ExpA): implement stable_softmax & unskip")
    def test_stable_softmax_extreme_logits(self) -> None:
        pass

    @unittest.skip("TODO(Stage1-ExpA): implement stable_sigmoid & unskip")
    def test_stable_sigmoid_branches(self) -> None:
        pass

    @unittest.skip("TODO(Stage1-ExpA): implement stable_logsumexp & unskip")
    def test_stable_logsumexp_equivalence(self) -> None:
        pass

    @unittest.skip("TODO(Stage1-ExpA): implement numerical_gradient & unskip")
    def test_finite_difference_gradient_check(self) -> None:
        pass


if __name__ == "__main__":
    unittest.main()
