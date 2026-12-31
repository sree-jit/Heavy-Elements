
#!/usr/bin/env python3
"""
Heavy Elements and Lanthanide Materials Modelling
Example: Cerium Dioxide (CeO2)

Crystal structure: Fluorite
Software: ASE, NumPy

Tasks:
1. Generate CeO2 unit cell.
2. Generate supercell.
3. Export CIF and XYZ structures.
4. Prepare structures for subsequent DFT calculations.
"""

from pathlib import Path
import numpy as np

from ase import Atoms
from ase.io import write


# ==========================================
# 1. CONFIGURATION
# ==========================================

MATERIAL = "CeO2"

LATTICE_CONSTANT = 5.411  # Angstrom; starting value

SUPERCELL = (2, 2, 2)

OUTPUT = Path("output")
OUTPUT.mkdir(exist_ok=True)


# ==========================================
# 2. FLUORITE CRYSTAL STRUCTURE
# ==========================================

def build_ceria():

    symbols = [
        "Ce", "Ce", "Ce", "Ce",
        "O", "O", "O", "O",
        "O", "O", "O", "O
    ]

    scaled_positions = [

        # Cerium FCC positions
        [0.0, 0.0, 0.0],
        [0.0, 0.5, 0.5],
        [0.5, 0.0, 0.5],
        [0.5, 0.5, 0.0],

        # Oxygen positions
        [0.25, 0.25, 0.25],
        [0.25, 0.25, 0.75],
        [0.25, 0.75, 0.25],
        [0.25, 0.75, 0.75],
        [0.75, 0.25, 0.25],
        [0.75, 0.25, 0.75],
        [0.75, 0.75, 0.25],
        [0.75, 0.75, 0.75]
    ]

    cell = np.eye(3) * LATTICE_CONSTANT

    atoms = Atoms(
        symbols=symbols,
        scaled_positions=scaled_positions,
        cell=cell,
        pbc=True
    )

    return atoms


# ==========================================
# 3. SUPERCELL GENERATION
# ==========================================

def generate_supercell():

    atoms = build_ceria()

    supercell = atoms.repeat(SUPERCELL)

    print("Material:", MATERIAL)

    print("Unit cell atoms:", len(atoms))

    print("Supercell atoms:", len(supercell))

    print("Chemical formula:",
          supercell.get_chemical_formula())

    return supercell


# ==========================================
# 4. EXPORT STRUCTURES
# ==========================================

def export_structure():

    atoms = generate_supercell()

    write(
        OUTPUT / "CeO2_supercell.cif",
        atoms
    )

    write(
        OUTPUT / "CeO2_supercell.xyz",
        atoms
    )

    print("\nCeO2 structure generation completed.")


if __name__ == "__main__":

    export_structure()
