"""shop/status.py, built test-first, then tested as a state machine
(Week 15 review: TDD in Part I, state transition testing in Part II).

Part A is the TDD story, in the order the tests were written. Each test
was run and seen to FAIL (red) before the code that makes it pass was
written (green); the code was then cleaned up with every test passing
(refactor). The comment on each test says what was red, and what the
smallest change to make it green was.

Part B is state transition testing: every valid transition once
(0-switch coverage), and every invalid (status, event) pair, which a
state table makes easy to list.
"""

import pytest

from shop.status import (
    EVENTS, PAID, PAYMENT_FAILED, PENDING, REFUNDED, STATUSES, TRANSITIONS,
    InvalidTransition, is_final, next_status,
)


# == Part A: the TDD cycles =================================================

class TestCycle1PaymentMovesAPendingOrderOn:
    # RED:   ImportError -- shop/status.py did not exist.
    # GREEN: def next_status(status, event): return "paid"   (yes, really)
    def test_a_successful_charge_pays_a_pending_order(self):
        assert next_status(PENDING, "charge_succeeded") == PAID

    # RED:   returned "paid".  GREEN: a two-entry dict, looked up by key.
    def test_a_failed_charge_fails_a_pending_order(self):
        assert next_status(PENDING, "charge_failed") == PAYMENT_FAILED


class TestCycle2IllegalChangesAreRefused:
    # RED:   KeyError leaked out of the dict lookup.
    # GREEN: catch KeyError, raise InvalidTransition with a clear message.
    def test_a_failed_order_cannot_be_paid_later(self):
        with pytest.raises(InvalidTransition,
                           match="cannot charge_succeeded an order that is payment_failed"):
            next_status(PAYMENT_FAILED, "charge_succeeded")


class TestCycle3Refunds:
    # RED:   InvalidTransition -- no ("paid", "refund") entry.
    # GREEN: one more entry in the dict.
    def test_a_paid_order_can_be_refunded(self):
        assert next_status(PAID, "refund") == REFUNDED

    # Passed at once (no red): cycle 2's rule already covered it. A test
    # that passes the first time it runs proves nothing until you have
    # seen it fail -- so it was checked by temporarily adding a
    # (PENDING, "refund") entry, and seen to fail.
    def test_an_unpaid_order_cannot_be_refunded(self):
        with pytest.raises(InvalidTransition):
            next_status(PENDING, "refund")

    # REFACTOR (all tests green throughout): status names became
    # constants, the dict became the public TRANSITIONS table, and
    # is_final() was derived from it instead of listing final statuses
    # by hand.
    def test_failed_and_refunded_orders_are_final(self):
        assert [s for s in STATUSES if is_final(s)] == [PAYMENT_FAILED, REFUNDED]


# == Part B: state transition testing =======================================
#
#   status \ event     charge_succeeded   charge_failed    refund
#   pending            paid               payment_failed   --
#   paid               --                 --               refunded
#   payment_failed     --                 --               --
#   refunded           --                 --               --
#
# 3 valid cells, 9 invalid ("--") cells. 12 tests cover the whole table.

@pytest.mark.parametrize("status, event, expected", [
    pytest.param(PENDING, "charge_succeeded", PAID, id="pending-paid"),
    pytest.param(PENDING, "charge_failed", PAYMENT_FAILED, id="pending-failed"),
    pytest.param(PAID, "refund", REFUNDED, id="paid-refunded"),
])
def test_every_valid_transition(status, event, expected):
    assert next_status(status, event) == expected


INVALID = [(s, e) for s in STATUSES for e in EVENTS if (s, e) not in TRANSITIONS]


@pytest.mark.parametrize("status, event", INVALID, ids=[f"{s}+{e}" for s, e in INVALID])
def test_every_invalid_transition_is_refused(status, event):
    with pytest.raises(InvalidTransition):
        next_status(status, event)


def test_the_state_table_has_twelve_cells():
    assert len(STATUSES) * len(EVENTS) == 12
    assert (len(TRANSITIONS), len(INVALID)) == (3, 9)
