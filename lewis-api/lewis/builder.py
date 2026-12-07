from models import LewisStructure
from parser import parse_molecule

def build(formula: str, charge: int) -> LewisStructure:
    """
    Build a Lewis structure for a given chemical formula.

    Args:
        formula (str): The chemical formula of the molecule
        charge (int): The overall charge of the molecule
    """
    molecule = parse_molecule(formula, charge)