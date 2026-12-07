"""PaymentClient with its HTTP session mocked (Week 5's Mock, side_effect,
and patch), for the Week 15 review -- and why these tests are not enough
(Week 10's "incorrect data format" defect).

Both tests pass with the outdated client that sends dollars instead of
cents:

    SHOP_PAYMENTS=dollars pytest tests/unit/test_payment_client_mocked.py   # 2 passed
    SHOP_PAYMENTS=dollars pytest tests/integration                          # fails: 502

A mock answers whatever its author expected. It cannot tell you that
PayFast would have rejected the request: only something that enforces
PayFast's rules can -- the fake PayFast (integration tests) or the
contract (contract tests).
"""

from unittest.mock import Mock, patch

import requests

from variants import PaymentClient


def accepted(charge_id):
    """A stand-in for a `requests.Response` to a successful charge."""
    response = Mock(status_code=201)
    response.json.return_value = {"id": charge_id, "status": "succeeded"}
    return response


def test_an_accepted_charge_returns_its_id():
    session = Mock()                                     # injected: no patch needed
    session.post.return_value = accepted("ch_1")
    client = PaymentClient("https://payfast.test", "sk_test_123", session=session)

    assert client.charge(2500, reference="order-1") == "ch_1"
    session.post.assert_called_once()


def test_a_network_failure_is_retried_with_the_same_idempotency_key():
    # No session is passed, so PaymentClient creates its own with
    # requests.Session(). patch() replaces that name for this block only.
    with patch("requests.Session") as Session:
        session = Session.return_value
        session.post.side_effect = [requests.ConnectionError("reset"),   # 1st call
                                    accepted("ch_1")]                     # 2nd call
        client = PaymentClient("https://payfast.test", "sk_test_123", retries=1)

        assert client.charge(2500, reference="order-1") == "ch_1"

    keys = [c.kwargs["headers"]["Idempotency-Key"] for c in session.post.call_args_list]
    assert keys == ["order-1", "order-1"]
