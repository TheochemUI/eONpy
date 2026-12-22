import importlib
import sys

import numpy as np
import pyeonclient
import pytest


@pytest.fixture
def eONpy():
    sys.modules.pop("eONpy", None)
    with pytest.warns(DeprecationWarning, match="import pyeonclient"):
        return importlib.import_module("eONpy")


def test_names_of_pyeonclient(eONpy):
    assert "Matter" in eONpy.__all__
    assert eONpy.__all__ == pyeonclient.__all__
    for name in eONpy.__all__:
        assert getattr(eONpy, name) is getattr(pyeonclient, name)


def test_energy_and_forces(eONpy):
    """Two atoms with the default Lennard-Jones potential, shifted at r = 15."""

    def energy(r):
        return 4 * (r**-12 - r**-6)

    parameters = eONpy.Parameters()
    potential = eONpy.make_potential(eONpy.PotType.LJ, parameters)
    matter = eONpy.Matter(potential, parameters)
    matter.resize(2)
    matter.cell = 40 * np.eye(3)
    matter.positions = np.array([[1.0, 2.0, 3.0], [2.25, 2.0, 3.0]])
    matter.masses = np.ones(2)
    matter.atomic_numbers = np.ones(2, dtype=int)

    r = 1.25
    force = 24 * (2 * r**-13 - r**-7)
    # There are about 20 roundings with a relative error of eps / 2 at most. The
    # difference between the two powers makes them at most 4 times as large.
    tolerance = 40 * np.finfo(float).eps
    np.testing.assert_allclose(
        matter.potential_energy, energy(r) - energy(15.0), rtol=tolerance
    )
    np.testing.assert_allclose(
        matter.forces, [[-force, 0, 0], [force, 0, 0]], rtol=tolerance
    )
