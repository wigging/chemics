"""
Tests for the wood thermal conductivity function.
"""

import chemics as cm
import pytest
from pytest import approx


def test_k_wood():
    k = cm.k_wood(0.54, 12.3, 10)
    assert k == approx(0.1567, rel=1e-2)


def test_k_wood_above_fsp_clamped():
    k_30 = cm.k_wood(0.54, 12.3, 30)
    k_50 = cm.k_wood(0.54, 12.3, 50)
    assert k_30 == approx(0.54 * (0.1941 + 0.004064 * 30) + 0.01864)
    assert k_50 == approx(0.54 * (0.1941 + 0.004064 * 50) + 0.01864)


def test_k_wood_invalid_shrinkage():
    with pytest.raises(ValueError):
        cm.k_wood(0.54, 120.0, 0.0)
