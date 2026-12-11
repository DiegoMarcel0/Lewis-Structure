from models import Molecule
from data.elements import ELEMENTS

def select_central_atom(molecule: Molecule) -> str:
    """
    Select the central atom for a given molecule based on the following criteria:
        1. The atom with the lowest count in the molecule is preferred.
        2. If there is a tie, the atom with the highest electronegativity is preferred.
        3. Hydrogen is never selected as the central atom unless it is the only atom present
    """
    sorted_atoms = sorted(
         molecule.atoms,
         key=lambda atomCount:(
                atomCount[1],
                ELEMENTS.get(atomCount[0],{}).get("Electronegativity") or float("inf"),
         )
    )
    central_element = sorted_atoms[0][0]
    if central_element == "H" and len(sorted_atoms)>1:
        central_element = sorted_atoms[1][0]
    # For no repetitions
    molecule.atoms = [
            (symbol, count-1) if symbol == central_element else (symbol, count)
            for symbol, count in molecule.atoms
        ]
    return central_element
