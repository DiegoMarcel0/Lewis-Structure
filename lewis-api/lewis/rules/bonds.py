from lewis.models import LewisStructure, Molecule
from lewis.data.elements import ELEMENTS

def simple_bound_maker(molecule: Molecule, central_element: str) -> LewisStructure:
    """
    Create a Lewis structure (just simple bounds) for a given molecule and central atom.
    """
    sorted_elements = sorted(
        molecule.atoms,
        key=lambda atomCount: (
            -ELEMENTS.get(atomCount[0],{}).get("Electronegativity") or float("inf"),
        ),
    )
    max_atoms = molecule.total_atoms
    lewis_structure = LewisStructure()
    lewis_structure.charge = molecule.charge
    lewis_structure.central_element = central_element
    lewis_structure.add_atom(central_element)
    sorted_elements = [
        (symbol, count -1) if symbol == central_element else (symbol, count)
        for symbol, count in sorted_elements
    ]
    
    lewis_structure.add_atoms(sorted_elements)
    for i in range(max_atoms):
        for j in range(i+1, max_atoms):
            if not lewis_structure.has_lone_pairs(i):
                break
            if not lewis_structure.is_alone(j):
                continue
            if not lewis_structure.has_lone_pairs(j):
                continue
            lewis_structure.add_bond(i, j, 2)
    return lewis_structure
        
            


