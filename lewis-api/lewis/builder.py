from models import LewisStructure
from parser import parse_molecule
from rules.central_atom import select_central_atom
from rules.bonds import simple_bound_maker

def build(formula: str, charge: int) -> LewisStructure:
    """
    Build a Lewis structure for a given chemical formula.

    Args:
        formula (str): The chemical formula of the molecule
        charge (int): The overall charge of the molecule
    """
    molecule = parse_molecule(formula, charge)
    central_atom = select_central_atom(molecule)
    lewis_structure = simple_bound_maker(molecule, central_atom)