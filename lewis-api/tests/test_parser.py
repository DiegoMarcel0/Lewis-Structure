import pytest


from lewis import parse_molecule, Molecule, ModelLimitReached


@pytest.mark.parametrize(
    "formula,charge,expected_atoms,expected_total",
    [
        ("H2O", 0, [("H", 2), ("O", 1)], 3),
        ("CO2", 0, [("C", 1), ("O", 2)], 3),
        ("NH4", 1, [("N", 1), ("H", 4)], 5),
        ("SO4", -2, [("S", 1), ("O", 4)], 5),
    ],
)
def test_parse_valid_formula(
    formula: str,
    charge: int,
    expected_atoms: list[tuple[str, int]],
    expected_total: int,
) -> None:
    mol = parse_molecule(formula, charge=charge)

    assert isinstance(mol, Molecule)
    assert mol.atoms == expected_atoms
    assert mol.charge == charge
    assert mol.total_atoms == expected_total


def test_parse_preserves_atom_order_and_to_dict() -> None:
    mol = parse_molecule("CH3OH", charge=0)

    assert mol.atoms == [("C", 1), ("H", 3), ("O", 1), ("H", 1)]
    assert mol.to_dict() == {"C": 1, "H": 4, "O": 1}


@pytest.mark.parametrize(
    "invalid_formula",
    [
        "",
        "   ",
        "h2o",      # Minúscula inicial no válida como símbolo químico
        "123",      # Sin elementos
        "H2@",      # Caracteres inválidos
    ],
)
def test_parse_invalid_formula_raises(invalid_formula: str) -> None:
    with pytest.raises(ModelLimitReached):
        parse_molecule(invalid_formula)