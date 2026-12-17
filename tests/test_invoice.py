from invoicekit import Invoice, LineItem


def test_line_total():
    assert LineItem("pen", 1.5, 4).total() == 6.0


def test_subtotal_and_tax_without_discount():
    inv = Invoice(tax_rate=0.1)
    inv.add("book", 20.0, 2)
    inv.add("pen", 5.0)
    assert inv.subtotal() == 45.0
    assert inv.tax() == 4.5
    assert inv.total() == 49.5


def test_discount_without_tax():
    inv = Invoice(discount_percent=10)
    inv.add("desk", 200.0)
    assert inv.discount() == 20.0
    assert inv.total() == 180.0
