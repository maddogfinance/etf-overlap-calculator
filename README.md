# ETF Overlap Calculator

[![Tests](https://github.com/maddogfinance/etf-overlap-calculator/actions/workflows/test.yml/badge.svg)](https://github.com/maddogfinance/etf-overlap-calculator/actions/workflows/test.yml)
[![MIT License](https://img.shields.io/badge/license-MIT-0b4f3c.svg)](LICENSE)

A small, transparent reference implementation of weight-based ETF holdings
overlap. It is dependency-free, tested, and uses synthetic data so the result
can be reproduced without relying on a proprietary feed.

Try real, dated ETF comparisons at [OverlapCheck](https://overlapcheck.com).

## Formula

For every security held by both portfolios, take the smaller portfolio weight
and add those contributions:

```text
overlap(A, B) = sum(min(wA(i), wB(i))) for every shared security i
```

The bundled example has 45% overlap by weight:

```text
AUR: min(40%, 20%) = 20%
BCN: min(25%, 30%) = 25%
Total overlap        = 45%
```

## Run it

```bash
git clone https://github.com/maddogfinance/etf-overlap-calculator.git
cd etf-overlap-calculator
python -m pip install -e .
python -m etf_overlap examples/synthetic_holdings.json
```

Or use the API:

```python
from etf_overlap import calculate_overlap

result = calculate_overlap(
    {"AUR": 40.0, "BCN": 25.0, "CDR": 35.0},
    {"AUR": 20.0, "BCN": 30.0, "FIR": 50.0},
)

print(result.weight_overlap)  # 45.0
print(result.shared_count)    # 2
```

Weights may be percentage points or fractions, but both inputs must use the
same unit. See the full [methodology and limitations](docs/methodology.md).

## What is intentionally not included

This repository contains no production holdings, issuer scrapers, security
identifier mappings, customer data, analytics, payment code, or deployment
configuration. The example tickers are fictional.

## Test

```bash
python -m unittest discover -s tests -v
```

## Citation

If this implementation helps you verify a result, cite the repository and the
dated source used for the underlying holdings. Holdings overlap changes when a
fund rebalances, so an as-of date is part of a reproducible result.

## License

[MIT](LICENSE)
