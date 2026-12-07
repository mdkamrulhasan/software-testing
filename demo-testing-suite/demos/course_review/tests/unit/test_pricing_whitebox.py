"""White-box tests for price_order(), designed from its code (Week 15
review, Part II): one test per path through its control-flow graph,
which also covers every DU pair of `discount` and `subtotal`.

The control-flow graph (node numbers as in the review reading):

    n1  subtotal = ...; discount = 0; coupon is not None?
    n2  code = coupon.upper(); code == "SAVE10"?
    n3  discount = subtotal // 10
    n4  code == "FLAT5"?
    n5  subtotal < FLAT5_MINIMUM_CENTS?
    n6  raise InvalidCoupon (minimum)
    n7  discount = 500
    n8  raise InvalidCoupon (unknown code)
    n9  return subtotal, discount, subtotal - discount

    Four decisions, no loops: 4 + 1 = 5 paths (cyclomatic complexity 5).

    path  nodes                 test
    P1    n1 n9                 test_p1_no_coupon
    P2    n1 n2 n3 n9           test_p2_save10
    P3    n1 n2 n4 n5 n7 n9     test_p3_flat5_accepted
    P4    n1 n2 n4 n5 n6        test_p4_flat5_refused
    P5    n1 n2 n4 n8           test_p5_unknown_code

  * Statement coverage: P2-P5 are enough (4 tests); P1's nodes are all
    on other paths too.
  * Branch coverage: needs P1 as well -- it is the only path that takes
    the False edge of n1 (no coupon). 5 tests.
  * Path coverage: the same 5 tests, because there are no loops.

DU pairs (d = definition, u = use; every pair has a def-clear path):

    variable   def        use                      covered by
    discount   n1 (= 0)   n9 (c-use, return)       P1
    discount   n3 (//10)  n9                       P2
    discount   n7 (= 500) n9                       P3
    subtotal   n1         n3 (c-use)               P2
    subtotal   n1         n5 (p-use, both edges)   P3 (False), P4 (True)
    subtotal   n1         n9 (c-use)               P1, P2, P3
    code       n2         n2, n4 (p-uses)          P2 / P3, P4, P5
"""

import pytest

from shop.errors import InvalidCoupon
from variants import price_order


def test_p1_no_coupon():
    assert price_order(1250, 2) == (2500, 0, 2500)


def test_p2_save10():
    assert price_order(1250, 2, "SAVE10") == (2500, 250, 2250)


def test_p3_flat5_accepted():
    assert price_order(1250, 2, "FLAT5") == (2500, 500, 2000)


def test_p4_flat5_refused():
    with pytest.raises(InvalidCoupon, match="at least"):
        price_order(300, 3, "FLAT5")


def test_p5_unknown_code():
    with pytest.raises(InvalidCoupon, match="unknown coupon code: NOPE"):
        price_order(1250, 1, "NOPE")
