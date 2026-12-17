# invoicekit

Small helpers for invoice math: line totals, percentage discounts, tax, and splitting a bill.

> **Benchmark repository.** This small library is part of the evaluation set for [CodeVerify Agent](https://github.com/Pranav5543/CodeVerify-Agent). It intentionally contains bugs, each reported as a GitHub issue, so the agent can be measured on reproducing and fixing them. Do not use it in production.

## Install

```bash
pip install -e ".[test]"
pytest
```

## Usage

```python
from invoicekit import Invoice, split_amount

inv = Invoice(tax_rate=0.1, discount_percent=10)
inv.add("book", 20.0, 2)
print(inv.total())
print(split_amount(100, 4))
```
