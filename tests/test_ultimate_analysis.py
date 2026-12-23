"""
Tests for ultimate analysis class object.
"""

import chemics as cm
from pytest import approx


def test_ultimate_bases():
    ult = cm.Ultimate([60.08, 5.44, 25.01, 0.88, 0.73, 7.86, 9.00], 'ad')
    assert ult.ar_basis == approx([46.86, 6.70, 39.04, 0.68, 0.56, 6.13, 29.02], rel=1e-1)


def test_ultimate_ho_false_mass_balance_and_roundtrip():
    ad_vals = [59.08, 4.43, 17.02, 0.88, 0.73, 7.86, 10.00]
    ult_ad = cm.Ultimate(ad_vals, 'ad', ADL=22, HO=False)
    assert sum(ult_ad.ar_basis) == approx(100.0, abs=1e-9)
    assert sum(ult_ad.d_basis) == approx(100.0, abs=1e-9)
    assert sum(ult_ad.daf_basis) == approx(100.0, abs=1e-9)

    ult_ar = cm.Ultimate(ult_ad.ar_basis, 'ar', ADL=22, HO=False)
    assert ult_ar.ad_basis == approx(ad_vals, abs=1e-9)
    assert ult_ar.d_basis == approx(ult_ad.d_basis, abs=1e-9)
    assert ult_ar.daf_basis == approx(ult_ad.daf_basis, abs=1e-9)

    ult_true_ad = cm.Ultimate([60.08, 5.44, 25.01, 0.88, 0.73, 7.86, 9.00], 'ad', ADL=22, HO=True)
    ult_true_ar = cm.Ultimate(ult_true_ad.ar_basis, 'ar', ADL=22, HO=True)
    assert ult_true_ar.ad_basis == approx(ult_true_ad.ad_basis, abs=1e-9)
    assert ult_true_ar.d_basis == approx(ult_true_ad.d_basis, abs=1e-9)
    assert ult_true_ar.daf_basis == approx(ult_true_ad.daf_basis, abs=1e-9)
