"""
Tests for `chemical_equation` module.
"""

import chemics as cm
from pytest import approx


# Functions to test
# ----------------------------------------------------------------------------

def test_eq1():
    eq = '2 HCl + 2 Na -> 2 NaCl + H2'
    ce = cm.ChemicalEquation(eq)
    assert ce.names is None
    assert ce.is_balanced() is True
    assert ce.rct_properties['HCl']['moles'] == approx(2)
    assert ce.rct_properties['HCl']['species'] == 'HCl'
    assert ce.rct_properties['HCl']['molwt'] == approx(36.458)
    assert ce.rct_properties['HCl']['mass'] == approx(72.916)
    assert ce.rct_properties['HCl']['molfrac'] == approx(0.5)
    assert ce.rct_properties['HCl']['massfrac'] == approx(0.613275)
    assert ce.rct_elements == {'H': 2.0, 'Cl': 2.0, 'Na': 2.0}
    assert ce.rct_moles == approx(4)
    assert ce.rct_mass == approx(118.896)


def test_eq2():
    eq = '5 NaCl + 3 H2O -> CH4 + 2.2 CHAR + CH2OHCHO + GCO2'
    names = {'CHAR': 'C', 'GCO2': 'CO2'}
    ce = cm.ChemicalEquation(eq, names)
    assert ce.is_balanced() is False
    assert ce.prod_properties['GCO2']['moles'] == approx(1)
    assert ce.prod_properties['GCO2']['species'] == 'CO2'
    assert ce.prod_properties['GCO2']['molwt'] == approx(44.009)
    assert ce.prod_properties['GCO2']['mass'] == approx(44.009)
    assert ce.prod_properties['GCO2']['molfrac'] == approx(0.19230769)
    assert ce.prod_properties['GCO2']['massfrac'] == approx(0.300345)
    assert ce.prod_elements == {'C': 6.2, 'H': 8.0, 'O': 4.0}
    assert ce.prod_moles == approx(5.2)
    assert ce.prod_mass == approx(146.5282)


def test_is_balanced_mismatched_elements():
    assert cm.ChemicalEquation('H2 + O2 -> N2 + Cl2').is_balanced() is False
    assert cm.ChemicalEquation('H2 + O2 -> H2').is_balanced() is False
    assert cm.ChemicalEquation('O2 + 2 H2 -> 2 H2O').is_balanced() is True
    assert cm.ChemicalEquation('0 H2 + O2 -> O2').is_balanced() is True


def test_parentheses_and_leading_dot_coeff():
    ce = cm.ChemicalEquation('Ca(OH)2 + 2 HCl -> CaCl2 + 2 H2O')
    assert ce.is_balanced() is True
    assert ce.rct_elements == {'Ca': 1.0, 'O': 2.0, 'H': 4.0, 'Cl': 2.0}

    ce_nested = cm.ChemicalEquation('Ca(Al(OH)4)2 -> CaO + Al2O3 + 4 H2O')
    assert ce_nested.is_balanced() is True
    assert ce_nested.rct_elements == {'Ca': 1.0, 'Al': 2.0, 'O': 8.0, 'H': 8.0}

    ce_dot = cm.ChemicalEquation('H2 + .5 O2 -> H2O')
    assert ce_dot.is_balanced() is True
    assert ce_dot.rct_properties['O2']['moles'] == approx(0.5)
    assert ce_dot.rct_elements == {'H': 2.0, 'O': 1.0}
