"""An order's lifecycle: which status changes are allowed (Week 15 review).

Built test-first (tests/unit/test_status.py tells the story, one
red-green-refactor cycle per test class), then used by OrderService
for the two changes it makes, and tested again as a state machine
(state transition testing, Weeks 8-9).

    pending --charge_succeeded--> paid --refund--> refunded
    pending --charge_failed-----> payment_failed

`payment_failed` and `refunded` are final: no event leaves them.
Refunds (US-4) are not yet offered by the API; the lifecycle already
knows the rule, so the API can be built on it later.
"""

PENDING = "pending"
PAID = "paid"
PAYMENT_FAILED = "payment_failed"
REFUNDED = "refunded"

TRANSITIONS = {
    (PENDING, "charge_succeeded"): PAID,
    (PENDING, "charge_failed"): PAYMENT_FAILED,
    (PAID, "refund"): REFUNDED,
}
STATUSES = (PENDING, PAID, PAYMENT_FAILED, REFUNDED)
EVENTS = ("charge_succeeded", "charge_failed", "refund")


class InvalidTransition(Exception):
    """The event is not allowed for an order in this status."""


def next_status(status, event):
    """Return the status an order moves to when `event` happens to it.

    Raises InvalidTransition if the event is not allowed in `status`.
    """
    try:
        return TRANSITIONS[(status, event)]
    except KeyError:
        raise InvalidTransition(f"cannot {event} an order that is {status}") from None


def is_final(status):
    """True if no event can move an order out of `status`."""
    return all((status, event) not in TRANSITIONS for event in EVENTS)
