"""Run the reference calculator against a JSON fixture."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .calculator import calculate_overlap


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate weight-based holdings overlap")
    parser.add_argument("input", type=Path, help="JSON file with portfolio_a and portfolio_b mappings")
    args = parser.parse_args()

    payload = json.loads(args.input.read_text(encoding="utf-8"))
    result = calculate_overlap(payload["portfolio_a"], payload["portfolio_b"])
    print(json.dumps(result.as_dict(), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
