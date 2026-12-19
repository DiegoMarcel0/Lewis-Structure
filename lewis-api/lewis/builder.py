from lewis.models import LewisStructure
from lewis.parser import parse_molecule
from lewis.rules.central_atom import select_central_atom
from lewis.rules.bonds import simple_bound_maker

def build(formula: str, charge: int = 0) -> LewisStructure:
    """
    Build a Lewis structure for a given chemical formula.

    Args:
        formula (str): The chemical formula of the molecule
        charge (int): The overall charge of the molecule
    """
    molecule = parse_molecule(formula, charge)
    central_element = select_central_atom(molecule)
    lewis_structure = simple_bound_maker(molecule, central_element)
    return lewis_structure