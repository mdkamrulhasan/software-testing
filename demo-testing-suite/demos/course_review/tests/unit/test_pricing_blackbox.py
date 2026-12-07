"""Black-box tests for price_order(), designed from US-3 alone (Week 15
review, Part II). Nothing here was chosen by reading shop/pricing.py.

  1. Equivalence partitions and boundary values for FLAT5's minimum (US-3.3)
  2. A decision table for the coupon rules (US-3.1 to US-3.5)
  3. Properties that must hold for every order (property-based testing)

The boundary test is the only test in the shop that fails with the
off-by-one in shop/pricing_boundary.py:

    SHOP_COUPONS=boundary pytest tests/unit/test_pricing_blackbox.py
"""

import pytest
from hypothesis import given
from hypothesis import strategies as st

from shop.errors import InvalidCoupon
from variants import price_order


# -- 1. EP and BVA: "FLAT5 can only be used on an order of $10.00 or more" ---
#
#   subtotal (cents):   ... 998  999 | 1000  1001 ...
#   partition:          too small    |   big enough
#   expected:           InvalidCoupon|   $5.00 off
#
# One boundary, two partitions: test the last value of one and the
# first value of the other. 999 = 333 x 3c; 1000 = 4 x 250c (a $2.50 card).

def test_flat5_just_below_the_minimum_is_refused():
    with pytest.raises(InvalidCoupon, match=r"at least \$10.00"):
        price_order(333, 3, "FLAT5")                    # 999 cents


def test_flat5_at_exactly_the_minimum_is_accepted():
    assert price_order(250, 4, "FLAT5") == (1000, 500, 500)


# -- 2. Decision table: which coupon rule applies --------------------------
#
#                        R1     R2       R3       R4       R5
#   C1 coupon given?     N      Y        Y        Y        Y
#   C2 code              -      SAVE10   FLAT5    FLAT5    other
#   C3 subtotal >= $10   -      -        Y        N        -
#   ---------------------------------------------------------------
#   A  discount          0      10%,     $5.00    refuse   refuse
#                               down     once     (US-3.3) (US-3.5)
#
# "-" means "does not matter": R2 holds for any subtotal, so one test
# per rule is enough. Each rule is one test; the id names the rule.

@pytest.mark.parametrize("unit_price, quantity, coupon, expected", [
    pytest.param(1250, 2, None, (2500, 0, 2500), id="R1-no-coupon"),
    pytest.param(199, 1, "SAVE10", (199, 19, 180), id="R2-save10-rounds-down"),
    pytest.param(1250, 2, "FLAT5", (2500, 500, 2000), id="R3-flat5-once-per-order"),
])
def test_coupon_rules_that_give_a_discount(unit_price, quantity, coupon, expected):
    assert price_order(unit_price, quantity, coupon) == expected


@pytest.mark.parametrize("unit_price, quantity, coupon, message", [
    pytest.param(300, 3, "FLAT5", "at least", id="R4-flat5-order-too-small"),
    pytest.param(1250, 1, "FREESTUFF", "unknown coupon code", id="R5-unknown-code"),
])
def test_coupon_rules_that_refuse(unit_price, quantity, coupon, message):
    with pytest.raises(InvalidCoupon, match=message):
        price_order(unit_price, quantity, coupon)


# -- 3. Properties: true for EVERY valid order -----------------------------

prices = st.integers(min_value=1, max_value=100_000)      # 1c to $1,000.00
quantities = st.integers(min_value=1, max_value=100)       # the API's limit


@given(unit_price=prices, quantity=quantities,
       coupon=st.sampled_from([None, "SAVE10", "save10", "FLAT5"]))
def test_every_priced_order_adds_up(unit_price, quantity, coupon):
    try:
        subtotal, discount, total = price_order(unit_price, quantity, coupon)
    except InvalidCoupon:
        assert coupon == "FLAT5" and unit_price * quantity < 1000
        return
    assert subtotal == unit_price * quantity
    assert 0 <= discount <= subtotal          # never a negative total
    assert total == subtotal - discount
    if coupon and coupon.upper() == "SAVE10":
        assert discount * 10 <= subtotal      # never more than 10% (US-3.1)
