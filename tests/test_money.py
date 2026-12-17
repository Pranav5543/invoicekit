import pytest

from invoicekit import round_money, split_amount


def test_round_money_basic():
    assert round_money(1.234) == 1.23
    assert round_money(1.236) == 1.24
    assert round_money(10) == 10.0


def test_split_even_amount():
    assert split_amount(90, 3) == [30.0, 30.0, 30.0]
    assert split_amount(10, 1) == [10.0]


def test_split_rejects_bad_parts():
    with pytest.raises(ValueError):
        split_amount(10, 0)
