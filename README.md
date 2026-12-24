# Exact Cent Allocation for ETL

Split integer-cent totals by weights without losing cents when rounding.

## How it works

Use the largest-remainder method with integer division. Equal remainders break ties by stable recipient ID. Negative totals allocate absolute cents and then reverse signs.

## Run the demo

Requires Python 3.11+ and no third-party packages.

```sh
python demo.py
python -m unittest -v
```

Expected demo output:

```text
{'platform': 34, 'support': 34, 'training': 33}
Reconciled cents: 101
```

## Scope

Educational offline demo with synthetic examples. No external services, real user data, or live model calls. This is a deterministic reconciliation utility, not accounting or tax policy. Different domain rules may require different rounding.
