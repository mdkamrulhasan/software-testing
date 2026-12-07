"""Pricing an order -- with an off-by-one at the FLAT5 minimum.

KNOWN DEFECT (deliberate, for the Week 15 review): `<=` where US-3.3
needs `<`, so an order of exactly $10.00 is refused FLAT5. One
character. Every test the shop had before the review still passes
with it -- unit, integration, contract, system, and acceptance -- and
the developer's unit tests cover 100% of the statements and branches
of price_order(). Only a boundary-value test (999 and 1000 cents)
sees it. See tests/unit/test_pricing_blackbox.py.

    SHOP_COUPONS=boundary pytest
"""

from shop.errors import InvalidCoupon

FLAT5_MINIMUM_CENTS = 1000


def price_order(unit_price_cents, quantity, coupon=None):
    """Return (subtotal_cents, discount_cents, total_cents) for an order.

    Raises InvalidCoupon if `coupon` is unknown or does not apply.
    """
    subtotal = unit_price_cents * quantity
    discount = 0
    if coupon is not None:
        code = coupon.upper()
        if code == "SAVE10":
            discount = subtotal // 10                 # US-3.1: rounded down
        elif code == "FLAT5":
            if subtotal <= FLAT5_MINIMUM_CENTS:       # KNOWN DEFECT: should be <
                raise InvalidCoupon("FLAT5 requires an order of at least $10.00")
            discount = 500                            # US-3.2: once per order
        else:
            raise InvalidCoupon(f"unknown coupon code: {coupon}")
    return subtotal, discount, subtotal - discount
