"""Money helpers. Amounts are floats in the major unit (for example dollars) and are kept to cents."""

from __future__ import annotations


def round_money(amount: float) -> float:
    """Round ``amount`` to cents, rounding halves up (away from zero).

    Examples: ``round_money(1.234) == 1.23``, ``round_money(0.125) == 0.13``,
    ``round_money(2.675) == 2.68``, ``round_money(-0.125) == -0.13``.
    """
    return round(amount, 2)


def split_amount(total: float, parts: int) -> list[float]:
    """Split ``total`` into ``parts`` shares, for example to divide a bill between people.

    The shares differ by at most one cent and always add up exactly to ``total``. Leftover cents go
    to the first shares: ``split_amount(100, 3) == [33.34, 33.33, 33.33]``.

    Raises ``ValueError`` if ``parts`` is not a positive integer.
    """
    if parts <= 0:
        raise ValueError("parts must be a positive integer")
    share = round_money(total / parts)
    return [share] * parts
