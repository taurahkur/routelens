"""Evidence ledger.

Rule of the design: a claim that is not bound to a retrievable source record is
never shown. Model-produced claims additionally need a verbatim quote, so a
fluent sentence cannot stand in for evidence.
"""

from dataclasses import asdict, dataclass


class UnsupportedClaim(ValueError):
    """Raised when a claim cannot be tied to a known source."""


@dataclass(frozen=True)
class Evidence:
    claim: str
    source_id: str
    locator: str
    as_of: str
    unit: str
    produced_by: str  # "calculator.v1" or "model:<name>"
    quote: str = ""


class EvidenceLedger:
    def __init__(self, known_sources: list[str] | set[str]) -> None:
        self._known = set(known_sources)
        self._items: list[Evidence] = []

    def add(self, ev: Evidence) -> Evidence:
        if ev.source_id not in self._known:
            raise UnsupportedClaim(f"unknown source_id: {ev.source_id}")
        if ev.produced_by.startswith("model:") and not ev.quote.strip():
            raise UnsupportedClaim(f"model claim needs a verbatim quote: {ev.claim!r}")
        self._items.append(ev)
        return ev

    @property
    def items(self) -> tuple[Evidence, ...]:
        return tuple(self._items)

    def to_rows(self) -> list[dict]:
        return [asdict(e) for e in self._items]

    def render(self) -> str:
        return "\n".join(
            f"- {e.claim} [{e.source_id} | {e.locator} | as of {e.as_of} | "
            f"{e.unit} | {e.produced_by}]"
            for e in self._items
        )
