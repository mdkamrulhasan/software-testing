"""Equivalence partitioning, boundary values, and negative tests for the
`quantity` field of POST /orders (Week 15 review, Part II).

validate_order() is a plain function in shop/api.py, so it is tested
here directly, as a unit, without Flask.

The requirement (SYS-2, as updated after Week 11's finding F1):
"A customer can order 1 to 100 units of one product."

    quantity:   ... -1  0 | 1  2 ... 99  100 | 101 ...      not an int
    partition:  invalid   |      valid       |  invalid      invalid
    boundaries:       0     1            100    101

The last partition is easy to forget: JSON can send 2.0, "2", true, or
null for a number. In Python, `True == 1` and isinstance(True, int) is
True, so a boolean is the classic case that slips through a careless
`isinstance` check.
"""

import pytest

from shop.api import MAX_QUANTITY, validate_order

QUANTITY_ERROR = f"quantity must be an integer from 1 to {MAX_QUANTITY}"


def order(quantity):
    return {"sku": "MUG", "quantity": quantity, "customer_email": "ana@example.com"}


@pytest.mark.parametrize("quantity", [
    pytest.param(1, id="lowest-valid"),
    pytest.param(2, id="just-above-lowest"),
    pytest.param(99, id="just-below-highest"),
    pytest.param(100, id="highest-valid"),
])
def test_valid_quantities_are_accepted(quantity):
    assert validate_order(order(quantity)) is None


@pytest.mark.parametrize("quantity", [
    pytest.param(0, id="just-below-lowest"),
    pytest.param(-1, id="negative"),
    pytest.param(101, id="just-above-highest"),
    pytest.param(10**30, id="F1-too-big-for-sqlite"),
])
def test_out_of_range_quantities_are_rejected(quantity):
    assert validate_order(order(quantity)) == QUANTITY_ERROR


@pytest.mark.parametrize("quantity", [
    pytest.param(2.0, id="float"),
    pytest.param("2", id="string"),
    pytest.param(True, id="boolean"),
    pytest.param(None, id="null"),
])
def test_quantities_that_are_not_integers_are_rejected(quantity):
    assert validate_order(order(quantity)) == QUANTITY_ERROR
