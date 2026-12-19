import networkx as nx
import pytest

from lewis import LewisStructure, build


def _element_counts(structure: LewisStructure) -> dict[str, int]:
    counts: dict[str, int] = {}
    for _, data in structure.graph.nodes(data=True):
        symbol = data["element"]
        counts[symbol] = counts.get(symbol, 0) + 1
    return counts


def _assert_all_single_bonds(graph: nx.Graph) -> None:
    assert graph.number_of_edges() > 0
    for u, v, data in graph.edges(data=True):
        assert data.get("order", 1) == 1, f"Enlace ({u}, {v}) no es simple: {data}"


@pytest.mark.parametrize(
    "formula,charge,expected_elements,expected_edges,expected_valence",
    [
        ("H2", 0, {"H": 2}, 1, 2),
        ("H2O", 0, {"O": 1, "H": 2}, 2, 8),
        ("NH3", 0, {"N": 1, "H": 3}, 3, 8),
        ("CH4", 0, {"C": 1, "H": 4}, 4, 8),
        ("CH3OH", 0, {"C": 1, "H": 4, "O": 1}, 5, 14),
        ("NH4", 1, {"N": 1, "H": 4}, 4, 8),
    ],
)
def test_simple_single_bond_molecules(
    formula: str,
    charge: int,
    expected_elements: dict[str, int],
    expected_edges: int,
    expected_valence: int,
) -> None:
    structure = build(formula=formula, charge=charge)
    try:

        assert isinstance(structure, LewisStructure)
        #assert structure.charge == charge
        #assert structure.total_valence_electrons == expected_valence
        assert nx.is_connected(structure.graph)
        assert structure.graph.number_of_edges() == expected_edges
        assert _element_counts(structure) == expected_elements
        _assert_all_single_bonds(structure.graph)
    except Exception as e:
        print(structure)
        raise e


