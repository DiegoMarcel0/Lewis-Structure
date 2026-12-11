from models import LewisStructure, Molecule
from data.elements import ELEMENTS

def simple_bound_maker(molecule: Molecule, central_element: str) -> LewisStructure:
    """
    Create a Lewis structure (just simple bounds) for a given molecule and central atom.
    """
    atoms_check_list = sorted(
        molecule.atoms,
        key=lambda atomCount: (
            -ELEMENTS.get(atomCount[0],{}).get("Electronegativity") or float("inf"),
        ),
    )
    max_atoms = sum((atom_count[1] for atom_count in molecule.atoms))
    lewis_structure = LewisStructure()
    lewis_structure.add_atom(central_element)
    lewis_structure.add_atoms(atoms_check_list)
    for i in range(max_atoms):
        for j in range(i, max_atoms):
            if not lewis_structure.has_lone_pairs(i):
                break
            if i == j or not lewis_structure.is_alone(j):
                continue
            if not lewis_structure.has_lone_pairs(j):
                continue
            lewis_structure.add_bond(i, j, 2)
        
            


