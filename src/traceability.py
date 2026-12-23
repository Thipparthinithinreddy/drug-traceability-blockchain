"""Core drug-traceability ledger.

Reconstructed, dependency-free version of the logic described in the
bachelor's project report: an admin adds drugs, tracing updates are
appended over time, and any user can view a drug's current status and
history. Records are hash-chained so later tampering is detectable,
which mirrors the tamper-evidence goal of the original Ethereum design
without needing a running blockchain for the demo.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass, field
from datetime import date


@dataclass
class TraceEvent:
    status: str  # e.g. "Production State", "Logistics: in shipment process"
    note: str = ""
    updated_on: str = field(default_factory=lambda: date.today().isoformat())


@dataclass
class Drug:
    name: str
    price: float
    quantity: int
    description: str
    image: str = ""
    history: list[TraceEvent] = field(default_factory=list)

    @property
    def current_status(self) -> str:
        return self.history[-1].status if self.history else "Unknown"

    @property
    def last_updated(self) -> str:
        return self.history[-1].updated_on if self.history else ""


@dataclass
class Block:
    index: int
    action: str
    payload: dict
    previous_hash: str
    hash: str = ""

    def compute_hash(self) -> str:
        raw = json.dumps(
            {
                "index": self.index,
                "action": self.action,
                "payload": self.payload,
                "previous_hash": self.previous_hash,
            },
            sort_keys=True,
        )
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()


class DrugTraceabilityLedger:
    """Append-only registry of drugs and their tracing updates."""

    def __init__(self) -> None:
        self.drugs: dict[str, Drug] = {}
        self.chain: list[Block] = []
        self._append("GENESIS", {})

    def _append(self, action: str, payload: dict) -> Block:
        previous = self.chain[-1].hash if self.chain else "0" * 64
        block = Block(
            index=len(self.chain),
            action=action,
            payload=payload,
            previous_hash=previous,
        )
        block.hash = block.compute_hash()
        self.chain.append(block)
        return block

    def add_drug(
        self,
        name: str,
        price: float,
        quantity: int,
        description: str,
        image: str = "",
        initial_status: str = "Production State",
    ) -> Drug:
        if name in self.drugs:
            raise ValueError(f"Drug already exists: {name}")
        drug = Drug(
            name=name,
            price=price,
            quantity=quantity,
            description=description,
            image=image,
            history=[TraceEvent(status=initial_status)],
        )
        self.drugs[name] = drug
        self._append("ADD_DRUG", asdict(drug))
        return drug

    def update_tracing(self, name: str, status: str, note: str = "") -> Drug:
        if name not in self.drugs:
            raise KeyError(f"Unknown drug: {name}")
        drug = self.drugs[name]
        event = TraceEvent(status=status, note=note)
        drug.history.append(event)
        self._append("UPDATE_TRACING", {"name": name, "event": asdict(event)})
        return drug

    def view_tracing(self) -> list[dict]:
        """Current tracing summary for every drug (the user-facing view)."""
        return [
            {
                "name": d.name,
                "price": d.price,
                "quantity": d.quantity,
                "description": d.description,
                "last_updated": d.last_updated,
                "current_tracing_info": d.current_status,
            }
            for d in self.drugs.values()
        ]

    def verify_chain(self) -> bool:
        """Return True if no recorded block has been altered."""
        for i, block in enumerate(self.chain):
            if block.hash != block.compute_hash():
                return False
            if i > 0 and block.previous_hash != self.chain[i - 1].hash:
                return False
        return True
