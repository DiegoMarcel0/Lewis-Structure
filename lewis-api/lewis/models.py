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

    atoms: tuple[AtomCount] = field(default_factory=list)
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
    def __str__(self) -> str:
        if not self.atoms:
            formula = "<empty>"
        else:
            formula = "".join(
                f"{symbol}{count if count != 1 else ''}"
                for symbol, count in self.atoms
            )

        if self.charge == 0:
            return formula
        magnitude = "" if abs(self.charge) == 1 else str(abs(self.charge))
        sign = "+" if self.charge > 0 else "-"
        return f"{formula} ({magnitude}{sign})"


@dataclass
class LewisStructure:
    """Lewis structure representation of a molecule, including its graph and charge."""

    graph: nx.Graph = field(default_factory=nx.Graph)
    charge: int = 0
    central_element: str = ""
    central_atom_id: int = 0

    _next_node_id: int = field(default=0, init=False, repr=False)

    @property
    def atom_count(self) -> int:
        return self.graph.number_of_nodes()

    @property
    def bond_count(self) -> int:
        return self.graph.number_of_edges()
    
    
    def is_alone(self, atom_id: int) -> bool:
        return self.graph.degree(atom_id) == 0

    
    def has_lone_pairs(self, atom_id: int) -> bool:
        return self.graph.nodes[atom_id].get("lone_pairs") !=0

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
        

    def __str__(self) -> str:
        lines = [
            f"LewisStructure",
            "Atoms:",
        ]

        for node_id, data in self.graph.nodes(data=True):
            label = data.get("element", "?")
            lone_pairs = data.get("lone_pairs", 0)
            formal_charge = data.get("formal_charge", 0)
            fc_str = f", fc={formal_charge:+d}" if formal_charge else ""
            lines.append(f"  - [{node_id}] {label} (lp={lone_pairs}{fc_str})")

        lines.append("Bonds:")
        for u, v, data in self.graph.edges(data=True):
            order = data.get("order", 1)
            symbol = {1: "-", 2: "=", 3: "#"}.get(order, f"({order})")
            u_label = self.graph.nodes[u].get("label", u)
            v_label = self.graph.nodes[v].get("label", v)
            lines.append(f"  - {u_label} {symbol} {v_label} (order={order})")

        return "\n".join(lines)