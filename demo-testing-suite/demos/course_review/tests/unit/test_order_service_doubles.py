"""OrderService alone, with each of the five test doubles (Weeks 4-5),
for the Week 15 review (Part I, "Isolating a unit").

OrderService has three collaborators: a database connection, a
repository, and a payment client. Integration tests (tests/integration)
give it real ones. Here each test replaces them, so OrderService's own
decisions are tested without PayFast, without HTTP, and in milliseconds.

    double   what it is                                 here
    dummy    passed, never used                         `connection`, `payments` when the SKU is unknown
    stub     returns canned answers                     DecliningPayments, a repository that finds nothing
    fake     a working, simplified implementation       an in-memory SQLite database
    spy      records how it was used, checked after     SpyPayments
    mock     expectations checked by the mock itself    Mock(spec=PaymentClient)

The last two tests show why a mocked `connection` must be a MagicMock:
OrderService uses it in `with` blocks, and only MagicMock supports the
context-manager protocol (__enter__ / __exit__).
"""

from unittest.mock import MagicMock, Mock, call

import pytest

from shop import db
from shop.errors import InvalidCoupon, PaymentDeclined, UnknownProduct
from shop.payments import PaymentClient
from shop.repository import OrderRepository
from variants import OrderService, price_order


# -- hand-written doubles ----------------------------------------------------

class NothingFound:
    """Stub repository: every product lookup finds nothing."""
    def get_product(self, sku):
        return None


class DecliningPayments:
    """Stub payment client: every card is declined."""
    def charge(self, amount_cents, reference):
        raise PaymentDeclined("card_declined")


class SpyPayments:
    """Spy payment client: accepts every charge and remembers it."""
    def __init__(self):
        self.charges = []

    def charge(self, amount_cents, reference):
        self.charges.append((amount_cents, reference))
        return f"ch_{len(self.charges)}"


@pytest.fixture
def fake_db():
    """Fake: a real SQLite database, but in memory -- no file, no server,
    gone when the test ends. Seeded with one product: MUG, $12.50 x 5."""
    connection = db.connect(":memory:")
    db.create_schema(connection)
    repository = OrderRepository(connection)
    with connection:
        repository.add_product("MUG", "Coffee mug", price_cents=1250, stock=5)
    yield connection, repository
    connection.close()


MUG = {"sku": "MUG", "name": "Coffee mug", "price_cents": 1250, "stock": 5}


def stock(repository, sku):
    return repository.get_product(sku)["stock"]


# -- dummy (and a stub repository) ---------------------------------------------

def test_dummy_unknown_product_never_touches_the_database_or_payments():
    unused = object()                      # dummy: any use would raise AttributeError
    service = OrderService(connection=unused, repository=NothingFound(),
                           payments=unused, pricing=price_order)
    with pytest.raises(UnknownProduct):
        service.place_order("NOPE", 1, "ana@example.com")


# -- stub (with the fake database) -----------------------------------------------

def test_stub_declined_card_gives_the_stock_back(fake_db):
    connection, repository = fake_db
    service = OrderService(connection, repository, DecliningPayments(),
                           pricing=price_order)

    with pytest.raises(PaymentDeclined):
        service.place_order("MUG", 2, "ana@example.com")

    assert stock(repository, "MUG") == 5
    assert repository.get_order(1)["status"] == "payment_failed"


# -- spy ---------------------------------------------------------------------------

def test_spy_the_discounted_total_is_what_gets_charged(fake_db):
    connection, repository = fake_db
    payments = SpyPayments()
    service = OrderService(connection, repository, payments, pricing=price_order)

    order = service.place_order("MUG", 2, "ana@example.com", coupon="FLAT5")

    assert payments.charges == [(2000, "order-1")]      # checked AFTER the call
    assert (order["status"], order["charge_id"]) == ("paid", "ch_1")


# -- mock --------------------------------------------------------------------------

def test_mock_charges_once_with_the_total_and_the_order_reference(fake_db):
    connection, repository = fake_db
    payments = Mock(spec=PaymentClient)                  # spec: only real methods
    payments.charge.return_value = "ch_42"
    service = OrderService(connection, repository, payments, pricing=price_order)

    service.place_order("MUG", 2, "ana@example.com", coupon="FLAT5")

    payments.charge.assert_called_once_with(2000, reference="order-1")


def test_mock_an_invalid_coupon_is_never_charged(fake_db):
    connection, repository = fake_db
    payments = Mock(spec=PaymentClient)
    service = OrderService(connection, repository, payments, pricing=price_order)

    with pytest.raises(InvalidCoupon):
        service.place_order("MUG", 2, "ana@example.com", coupon="BOGUS")

    payments.charge.assert_not_called()
    assert stock(repository, "MUG") == 5


def test_mock_spec_catches_a_misspelled_method():
    payments = Mock(spec=PaymentClient)
    with pytest.raises(AttributeError):
        payments.chrage(2000, reference="order-1")     # a plain Mock() would accept it


# -- Mock vs. MagicMock: the connection is used in `with` blocks --------------------

def test_a_plain_mock_cannot_stand_in_for_the_connection():
    repository = Mock(spec=OrderRepository)
    repository.get_product.return_value = MUG
    service = OrderService(Mock(), repository, Mock(spec=PaymentClient),
                           pricing=price_order)

    with pytest.raises(TypeError, match="context manager"):
        service.place_order("MUG", 2, "ana@example.com")


def test_magicmock_supports_with_so_every_call_can_be_checked():
    connection = MagicMock()                             # supports __enter__/__exit__
    repository = Mock(spec=OrderRepository)
    repository.get_product.return_value = MUG
    repository.reserve_stock.return_value = True
    repository.create_order.return_value = 7
    payments = Mock(spec=PaymentClient)
    payments.charge.return_value = "ch_1"
    service = OrderService(connection, repository, payments, pricing=price_order)

    service.place_order("MUG", 2, "ana@example.com")

    assert repository.mock_calls[:3] == [
        call.get_product("MUG"),
        call.reserve_stock("MUG", 2),
        call.create_order("MUG", 2, "ana@example.com", subtotal_cents=2500,
                          discount_cents=0, total_cents=2500, coupon=None),
    ]
    repository.update_order.assert_called_once_with(7, "paid", "ch_1")
    assert connection.__enter__.call_count == 2          # two transactions
