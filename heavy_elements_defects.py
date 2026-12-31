
#!/usr/bin/env python3
"""
Defect Formation Energy Calculator
Heavy-element Oxides

Example:
Oxygen vacancy in CeO2 or UO2.

All energies are in eV.
"""

def calculate_defect_energy(
    defect_energy,
    bulk_energy,
    atom_changes,
    chemical_potentials,
    charge=0,
    fermi_level=0.0,
    vbm=0.0,
    potential_alignment=0.0,
    correction=0.0
):

    chemical_term = sum(
        atom_changes[element] *
        chemical_potentials[element]
        for element in atom_changes
    )

    energy = (
        defect_energy
        - bulk_energy
        - chemical_term
        + charge * (
            fermi_level
            + vbm
            + potential_alignment
        )
        + correction
    )

    return energy


if __name__ == "__main__":

    # Illustrative energies only.

    E_defect = -500.0
    E_bulk = -510.0

    # One oxygen atom removed.
    atom_changes = {
        "O": -1
    }

    chemical_potentials = {
        "O": -4.5
    }

    formation_energy = calculate_defect_energy(
        E_defect,
        E_bulk,
        atom_changes,
        chemical_potentials
    )

    print("Heavy Element Defect Analysis")
    print("-----------------------------")

    print(
        f"Defect formation energy: "
        f"{formation_energy:.4f} eV"
    )
