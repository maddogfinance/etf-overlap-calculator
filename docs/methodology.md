# Methodology

## Definition

Let portfolio `A` assign weight `wA(i)` to security `i`, and portfolio `B`
assign `wB(i)`. Weight-based holdings overlap is:

```text
overlap(A, B) = sum(min(wA(i), wB(i))) for every i held by both A and B
```

If both portfolios use percentage-point weights, the result is a percentage.
If they use decimal fractions, the result is a fraction. Do not mix units.

This measure answers: **what portion of the two portfolios is economically
duplicated at the individual-security level?** It is symmetric, so swapping A
and B does not change the result.

## Synthetic example

Portfolio A holds AUR at 40%, BCN at 25%, and three other securities. Portfolio
B holds AUR at 20%, BCN at 30%, and three different securities.

- AUR contributes `min(40, 20) = 20`
- BCN contributes `min(25, 30) = 25`
- Weight overlap is `20 + 25 = 45%`
- Two of the five positions in each portfolio are shared, so count overlap is 40%

Weight overlap and count overlap answer different questions. A portfolio can
share many tiny positions while having little overlap by weight.

## Identifier matching

This repository uppercases and trims supplied identifiers. That is sufficient
for the fictional fixture, not for production-grade fund data. Real systems
should resolve share classes, cross-listings, changed symbols, depositary
receipts, and issuer-specific identifiers before matching.

Positions reported with exactly zero weight are ignored and are not counted as
holdings. Inputs are otherwise used as supplied and are not silently normalized
to total 100%.

## Assumptions and limitations

- Results are only comparable when the holdings snapshots use compatible dates.
- Cash, futures, swaps, options, and other derivatives may require separate rules.
- Published holdings may omit, round, aggregate, or lag small positions.
- Portfolio weights may not total exactly 100% because of cash or rounding.
- Holdings overlap is not return correlation, factor overlap, or investment advice.
- The reference implementation does not download, license, or redistribute fund holdings.

## Reproducibility

The package has no runtime dependencies. The included fixture is entirely
synthetic. Run the automated tests and CLI example:

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
python -m etf_overlap examples/synthetic_holdings.json
```
