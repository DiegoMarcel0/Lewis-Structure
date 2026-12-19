import re

from lewis.exceptions import BadMolecule, ModelLimitReached
from lewis.models import Molecule
from lewis.data.elements import ELEMENTS

def parse_molecule(formula: str, charge: int) -> Molecule:
        """
        Parse a chemical formula into a Molecule object.
        """
        if not formula.isalnum():
            raise BadMolecule
        
        result = re.findall(r'[A-Z][a-z]*[0-9]*', formula)
        molecule = Molecule(atoms=[], charge=charge)
        try:
            #
            for res in result:
                atomicity = 1
                atomicity_text = re.findall(r'[0-9]+', res)
                if atomicity_text != []:
                    atomicity = int(atomicity_text[0])
                molecule.atoms.append((re.findall(r'[A-Z][a-z]*', res)[0], atomicity))
        except:
            raise BadMolecule
        validate_molecule(molecule)
        return molecule

def validate_molecule(molecule: Molecule):
    """
    Validate a Molecule object to ensure it is chemically valid.
    """
    if len(molecule.atoms) == 0:
        raise BadMolecule
    for atom, _ in molecule.atoms:
        if atom not in ELEMENTS:
            raise BadMolecule(f"Invalid element: {atom}")
        if ELEMENTS[atom]["NumberofValence"] is None:
            raise ModelLimitReached(f"Element not supported: {atom}")
    return
    