
#!/usr/bin/env python3
"""
Relativistic DFT Input Preparation
Example: CeO2

Engine: Quantum ESPRESSO

Note:
The pseudopotentials must be selected for the
appropriate scalar-relativistic or fully
relativistic calculation.
"""

from pathlib import Path
from ase.io import read


INPUT = Path("output/CeO2_supercell.cif")

OUTPUT = Path("output")

PSEUDO_DIR = Path("input/pseudopotentials")

PSEUDOS = {
    "Ce": "Ce.pbe-spdn-kjpaw_psl.1.0.0.UPF",
    "O": "O.pbe-n-kjpaw_psl.1.0.0.UPF"
}

MASSES = {
    "Ce": 140.116,
    "O": 15.999
}

# Starting value only; must be justified and tested.
HUBBARD_U_CE = 5.0

ECUTWFC = 80
ECUTRHO = 640

KPOINTS = (2, 2, 2)


def generate_input():

    atoms = read(INPUT)

    elements = sorted(
        set(atoms.get_chemical_symbols())
    )

    content = f"""
&CONTROL
 calculation = 'scf',
 prefix = 'CeO2',
 outdir = './tmp',
 pseudo_dir = '{PSEUDO_DIR.resolve()}',
 tstress = .true.,
 tprnfor = .true.,
/
&SYSTEM
 ibrav = 0,
 nat = {len(atoms)},
 ntyp = {len(elements)},
 ecutwfc = {ECUTWFC},
 ecutrho = {ECUTRHO},
 occupations = 'fixed',
 nspin = 2,
/
&ELECTRONS
 conv_thr = 1.0d-8,
 mixing_beta = 0.3,
/
"""

    # Hubbard syntax for supported modern QE versions.
    # Confirm the exact correlated-orbital label and
    # pseudopotential compatibility before running.
    content += f"""
HUBBARD (ortho-atomic)
U Ce-4f {HUBBARD_U_CE}
"""

    content += "\nATOMIC_SPECIES\n"

    for element in elements:

        content += (
            f"{element} {MASSES[element]} "
            f"{PSEUDOS[element]}\n"
        )

    content += "\nCELL_PARAMETERS angstrom\n"

    for vector in atoms.cell.array:

        content += (
            f"{vector[0]:.10f} "
            f"{vector[1]:.10f} "
            f"{vector[2]:.10f}\n"
        )

    content += "\nATOMIC_POSITIONS crystal\n"

    for atom, position in zip(
        atoms,
        atoms.get_scaled_positions()
    ):

        content += (
            f"{atom.symbol} "
            f"{position[0]:.10f} "
            f"{position[1]:.10f} "
            f"{position[2]:.10f}\n"
        )

    content += f"""
K_POINTS automatic
{KPOINTS[0]} {KPOINTS[1]} {KPOINTS[2]} 0 0 0
"""

    filename = OUTPUT / "CeO2_dft.in"

    filename.write_text(content)

    print("DFT input generated:", filename)


if __name__ == "__main__":

    generate_input()
