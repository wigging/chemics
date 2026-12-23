"""
Chemics package for chemical engineering.
"""

from .atm_pressure import patm
from .atomic_elements import atomic_elements
from .biomass_composition import biocomp, plot_biocomp
from .chemical_equation import ChemicalEquation
from .conversions import massfrac_to_molefrac, molefrac_to_massfrac, slm_to_lpm
from .dimensionless_numbers import (
    archimedes,
    biot,
    flow_regime,
    peclet,
    prandtl,
    pyrolysis_one,
    pyrolysis_two,
    reynolds,
    schmidt,
    sherwood,
)
from .gas import Gas
from .gas_mixture import GasMixture
from .liquid import Liquid
from .molecular_weight import molecular_weight
from .proximate_analysis import Proximate
from .ultimate_analysis import Ultimate
from .wood import cp_wood, k_wood

__all__ = [
    "ChemicalEquation",
    "Gas",
    "GasMixture",
    "Liquid",
    "Proximate",
    "Ultimate",
    "archimedes",
    "atomic_elements",
    "biocomp",
    "biot",
    "cp_wood",
    "flow_regime",
    "k_wood",
    "massfrac_to_molefrac",
    "molecular_weight",
    "molefrac_to_massfrac",
    "patm",
    "peclet",
    "plot_biocomp",
    "prandtl",
    "pyrolysis_one",
    "pyrolysis_two",
    "reynolds",
    "schmidt",
    "sherwood",
    "slm_to_lpm",
]
