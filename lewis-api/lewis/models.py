from __future__ import annotations

from dataclasses import dataclass, field
from typing import TypeAlias

import networkx as nx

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
    total_valence_electrons: int = 0

    @property
    def atom_count(self) -> int:
        return self.graph.number_of_nodes()

    @property
    def bond_count(self) -> int:
        return self.graph.number_of_edges()