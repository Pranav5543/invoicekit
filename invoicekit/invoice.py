"""Invoices made of line items, with an optional percentage discount and a tax rate."""

from __future__ import annotations

from dataclasses import dataclass, field

from invoicekit.money import round_money


@dataclass
class LineItem:
    description: str
    unit_price: float
    quantity: int = 1

    def total(self) -> float:
        """Price of this line: ``unit_price * quantity``, rounded to cents."""
        return round_money(self.unit_price * self.quantity)


@dataclass
class Invoice:
    """An invoice.

    How the totals are calculated:

    1. ``subtotal`` is the sum of the line totals.
    2. ``discount`` is ``discount_percent`` of the subtotal.
    3. Tax is charged on the *discounted* subtotal (subtotal minus discount), at ``tax_rate``
       (``0.1`` means 10%).
    4. ``total`` is the discounted subtotal plus tax.
    """

    items: list[LineItem] = field(default_factory=list)
    tax_rate: float = 0.0
    discount_percent: float = 0.0

    def add(self, description: str, unit_price: float, quantity: int = 1) -> LineItem:
        item = LineItem(description, unit_price, quantity)
        self.items.append(item)
        return item

    def subtotal(self) -> float:
        return round_money(sum(item.total() for item in self.items))

    def discount(self) -> float:
        return round_money(self.subtotal() * self.discount_percent / 100)

    def tax(self) -> float:
        return round_money(self.subtotal() * self.tax_rate)

    def total(self) -> float:
        return round_money(self.subtotal() - self.discount() + self.tax())
