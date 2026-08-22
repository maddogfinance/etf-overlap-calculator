"""Reference implementation for weight-based holdings overlap.

Weights may be expressed as percentage points (7.5) or fractions (0.075), but
both portfolios must use the same unit. The result preserves that unit.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from math import fsum, isfinite
from numbers import Real
from typing import Mapping


@dataclass(frozen=True, slots=True)
class SharedPosition:
    """One security held by both portfolios."""

    security_id: str
    weight_a: float
    weight_b: float
    contribution: float


@dataclass(frozen=True, slots=True)
class OverlapResult:
    """Weight- and count-based overlap summary."""

    weight_overlap: float
    shared_count: int
    portfolio_a_count: int
    portfolio_b_count: int
    count_overlap_percent: float
    shared: tuple[SharedPosition, ...]

    def as_dict(self) -> dict[str, object]:
        """Return a JSON-serializable representation."""

        return {
            "weight_overlap": self.weight_overlap,
            "shared_count": self.shared_count,
            "portfolio_a_count": self.portfolio_a_count,
            "portfolio_b_count": self.portfolio_b_count,
            "count_overlap_percent": self.count_overlap_percent,
            "shared": [asdict(position) for position in self.shared],
        }


def _validated(portfolio: Mapping[str, float], label: str) -> dict[str, float]:
    if not isinstance(portfolio, Mapping):
        raise TypeError(f"{label} must be a mapping of security identifier to weight")

    result: dict[str, float] = {}
    for raw_identifier, raw_weight in portfolio.items():
        if not isinstance(raw_identifier, str) or not raw_identifier.strip():
            raise ValueError(f"{label} contains an empty or non-string identifier")
        if isinstance(raw_weight, bool) or not isinstance(raw_weight, Real):
            raise TypeError(f"weight for {raw_identifier!r} in {label} must be numeric")

        identifier = raw_identifier.strip().upper()
        weight = float(raw_weight)
        if not isfinite(weight) or weight < 0:
            raise ValueError(f"weight for {identifier!r} in {label} must be finite and non-negative")
        if identifier in result:
            raise ValueError(f"{label} contains duplicate identifier {identifier!r} after normalization")
        if weight == 0:
            continue
        result[identifier] = weight
    return result


def calculate_overlap(
    portfolio_a: Mapping[str, float],
    portfolio_b: Mapping[str, float],
) -> OverlapResult:
    """Calculate holdings overlap using the minimum-weight method.

    For every security present in both portfolios, its contribution is the
    smaller of its two weights. Weight overlap is the sum of all contributions.

    Security identifiers are stripped and uppercased. Production systems should
    resolve share classes and cross-listings to durable identifiers before using
    this function.
    """

    a = _validated(portfolio_a, "portfolio_a")
    b = _validated(portfolio_b, "portfolio_b")
    shared_ids = sorted(set(a).intersection(b))

    shared = tuple(
        sorted(
            (
                SharedPosition(
                    security_id=identifier,
                    weight_a=a[identifier],
                    weight_b=b[identifier],
                    contribution=min(a[identifier], b[identifier]),
                )
                for identifier in shared_ids
            ),
            key=lambda position: (-position.contribution, position.security_id),
        )
    )
    denominator = max(len(a), len(b))

    return OverlapResult(
        weight_overlap=fsum(position.contribution for position in shared),
        shared_count=len(shared),
        portfolio_a_count=len(a),
        portfolio_b_count=len(b),
        count_overlap_percent=(100.0 * len(shared) / denominator) if denominator else 0.0,
        shared=shared,
    )
