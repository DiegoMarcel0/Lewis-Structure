from __future__ import annotations

from dataclasses import dataclass, field
from typing import TypeAlias

import networkx as nx

from lewis.data.elements import ELEMENTS

# Type alias for a tuple representing an atom and its count in a molecule
AtomCount: TypeAlias = tuple[str, int]


@dataclass
class Molecule:
    """Parsed representation of a molecule, including its atoms and overall charge."""

    atoms: list[AtomCount] = field(default_factory=list)
    charge: int = 0

    @property
    def total_atoms(self) -> int:
        return sum(count for _, count in self.atoms)

    def to_dict(self) -> dict[str, int]:
        """Return a dictionary with the total count of each atom in the molecule."""
        totals: dict[str, int] = {}
        for symbol, count in self.atoms:
            totals[symbol] = totals.get(symbol, 0) + count
        return totals


@dataclass
class LewisStructure:
    """Lewis structure representation of a molecule, including its graph and charge."""

    graph: nx.Graph
    charge: int = 0
    #central_element: str = ""

    _next_node_id: int = field(default=0, init=False, repr=False)

    @property
    def atom_count(self) -> int:
        return self.graph.number_of_nodes()

    @property
    def bond_count(self) -> int:
        return self.graph.number_of_edges()
    
    @property
    def is_alone(self, atom_id) -> bool:
        return self.graph.degree(atom_id) != 0

    @property
    def has_lone_pairs(self, atom_id) -> bool:
        return self.graph.nodes[atom_id].get("lone_pairs")

    def add_atom(self, element: str) -> None:
        node_id = self._next_node_id
        self._next_node_id += 1
        attrs: dict[str, object] = {
            "element": element,
            "lone_pairs": ELEMENTS.get(element, {}).get("NumberofValence") or 0,
        }
        self.graph.add_node(node_id, **attrs)
        #return node_id
    
    def add_bond(self, u:int, v: int, weight:int) -> None:
        self.graph.nodes[u]["lone_pairs"] -= 1
        self.graph.nodes[v]["lone_pairs"] -= 1
        self.graph.add_edge(u, v, weight = weight)

    def add_atoms(self, elements: list[(str, int)]) -> None:
        for element, count in elements:
            for _ in range(count):
                self.add_atom(element)
