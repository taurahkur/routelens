"""Deterministic computation.

Every number that appears in an answer is produced here, never by the generative
model. Each result carries `method`, `unit` and a human-readable `detail` so the
figure can be audited and recomputed.
"""


class CalculationError(ValueError):
    pass


def frequency_delta(before: float, after: float, unit: str = "trips/day") -> dict:
    """Relative change in service frequency, expressed in percent of the baseline."""
    if before <= 0:
        raise CalculationError("baseline 'before' must be greater than zero")
    pct = (after - before) / before * 100.0
    return {
        "value": round(pct, 1),
        "unit": "%",
        "basis_unit": unit,
        "method": "frequency_delta.v1",
        "detail": f"({after:g} - {before:g}) / {before:g} * 100",
    }


def coverage_ratio(served: float, total: float) -> dict:
    """Share of a total covered by a subset, in percent."""
    if total <= 0:
        raise CalculationError("'total' must be greater than zero")
    if served < 0 or served > total:
        raise CalculationError("'served' must be within [0, total]")
    pct = served / total * 100.0
    return {
        "value": round(pct, 1),
        "unit": "%",
        "basis_unit": "zones",
        "method": "coverage_ratio.v1",
        "detail": f"{served:g} / {total:g} * 100",
    }


def per_capita(value: float, population: float, unit: str = "per 1,000 residents") -> dict:
    if population <= 0:
        raise CalculationError("'population' must be greater than zero")
    result = value / population * 1000.0
    return {
        "value": round(result, 2),
        "unit": unit,
        "basis_unit": "count",
        "method": "per_capita.v1",
        "detail": f"{value:g} / {population:g} * 1000",
    }


def format_value(result: dict) -> str:
    """Render a calculation result with its unit, never without it."""
    value = result["value"]
    sign = "+" if value > 0 else ""
    return f"{sign}{value:g}{result['unit']}"
