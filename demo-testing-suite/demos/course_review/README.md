# Week 15 demo: the course review, on one shop

The code behind the reading *Course Review: One Shop, Every Level, Every
Technique* (Week 15). It is Weeks 13–14's shop
(`../continuous_advanced_testing/`), with the earlier weeks' techniques
(Weeks 2–8) **re-done on the shop's own code**, so that every concept
in the course has at least one test here, on code students already know.

Every listing and output in the reading comes from running these files
with Python 3.13, pytest 9.1, pytest-xdist 3.8, pytest-cov 7.1, hypothesis
6, pytest-bdd 9.0, Flask 3.1, and requests 2.34.
`../continuous_advanced_testing/` is unchanged: its readings quote it
line by line (and its `tests/unit/test_pricing.py` keeps the imposed
bug used in class).

A two-page command cheat sheet, with the expected result of every command, is in
`reading_materials/w15_course_review_cheatsheet.pdf` (also the reading's appendix).

**Run every command from this folder:**

```bash
cd demos/course_review
pip install -r ../../requirements.txt
pytest                      # 129 passed, about 11 s
python pipeline.py          # every level, cheapest first
```

## The tests, by level (Part I of the reading, top-down)

| Level | Folder / marker | Tests | Time | Test basis |
|---|---|---|---|---|
| Acceptance | `-m acceptance` (`tests/acceptance/`) | 17 | ~4 s | `specs/user_stories.md` |
| System | `-m system` (`tests/system/`) | 23 | ~5 s | `specs/system_requirements.md` |
| Contract | `tests/contract/` | 7 | <1 s | `contracts/shop-payfast.json` |
| Integration | `tests/integration/` | 20 | <1 s | `specs/shop_api.md`, `specs/payment_provider_api.md` |
| Unit | `tests/unit/` | 62 | <1 s | docstrings, user stories, and the code itself |

## What is new since Week 14

| File | Concept (week) | What it shows |
|---|---|---|
| `shop/status.py` | TDD (4); state transitions (8) | The order lifecycle, built test-first; `OrderService` now uses it |
| `tests/unit/test_status.py` | TDD (4); state transition testing (8) | The three red–green–refactor cycles, then all 12 cells of the state table |
| `tests/unit/test_order_service_doubles.py` | Test doubles (4); Mock vs. MagicMock, `spec` (5) | `OrderService` with a dummy, a stub, a fake (in-memory SQLite), a spy, and a mock; why `connection` needs a `MagicMock` |
| `tests/unit/test_payment_client_mocked.py` | `patch`, `side_effect` (5); when not to mock (10) | `PaymentClient` with a mocked HTTP session: passes even when the client sends dollars |
| `tests/unit/test_validate_order.py` | EP, BVA, negative testing (3) | `quantity` from 0/1 to 100/101, and the not-an-integer partition (`True`!) |
| `tests/unit/test_pricing_blackbox.py` | BVA (3); decision tables, property-based testing (8) | FLAT5 at 999 and 1000 cents; five coupon rules; properties of every order |
| `tests/unit/test_pricing_whitebox.py` | CFG, statement/branch/path coverage (5); DU pairs (6) | One test per path of `price_order()` (5 paths); the DU-pair table in its docstring |
| `tests/integration/test_checkout_pairwise.py` | Pairwise testing (8–9) | Week 8's pairwise rows, now on the shop and with expected results; row 3 shows masking |
| `shop/pricing_boundary.py` | Coverage ≠ correctness (7) | **Defective:** `<=` for `<` at FLAT5's $10.00 minimum |
| `shop/payments_dollars.py` | Integration (10); mocks (5) | **Defective:** Week 10's outdated client, `amount` in dollars |
| `tests/acceptance/features/coupons.feature` | Acceptance (11) | New example: 4 greeting cards at $2.50 with FLAT5 pay $5.00 |
| `pipeline.py` | Continuous testing (13) | Stages back in pipeline order (acceptance last) |

`variants.py` gained `SHOP_COUPONS=boundary` and `SHOP_PAYMENTS=dollars`.
`tests/unit/test_pricing.py` is the Week 11 developer's file, with the
correct `3750`.

## The demos

### 100% coverage, and a defect nothing saw

```bash
pytest tests/unit/test_pricing.py --cov=shop.pricing --cov-branch --cov-report=term-missing
#   shop/pricing.py      15      0      8      0   100%

SHOP_COUPONS=boundary pytest tests/unit/test_pricing.py      # 8 passed
SHOP_COUPONS=boundary pytest tests/unit/test_pricing_blackbox.py
#   FAILED ...test_flat5_at_exactly_the_minimum_is_accepted
```

With `SHOP_COUPONS=boundary`, all 67 tests the shop had at the end of
Week 14 pass. The BVA unit test and the new acceptance example fail.
The property-based test fails only sometimes: with
`--hypothesis-seed` 1 to 10, it found the boundary in 2 of 10 runs.

### Statement coverage is not branch coverage

```bash
pytest tests/unit/test_pricing_whitebox.py -k "not p1" --cov=shop.pricing --cov-branch --cov-report=term-missing
#   shop/pricing.py      15      0      8      1    96%   18->28
```

No statement is missed; one branch (no coupon at all) is.

### A mock agrees with its author

```bash
SHOP_PAYMENTS=dollars pytest tests/unit/test_payment_client_mocked.py   # 2 passed
SHOP_PAYMENTS=dollars pytest tests/integration                          # 12 failed, 8 passed
#   PaymentError: provider rejected the request: 400
#   {"error":"amount must be a positive integer number of cents"}
```

### Each defect, and the first stage that sees it

```bash
python pipeline.py                                   # passed
SHOP_COUPONS=boundary python pipeline.py             # FAILED at unit (61/62; 60/62 when Hypothesis also finds it)
SHOP_COUPONS=per_unit python pipeline.py             # FAILED at unit (56/62)
SHOP_PAYMENTS=dollars python pipeline.py             # FAILED at integration (8/20)
SHOP_PAYMENTS=no_idempotency python pipeline.py      # FAILED at unit (61/62)
SHOP_SERVICE=racy python pipeline.py                 # FAILED at unit (61/62)
```

Compare Week 13, where `per_unit` got through to acceptance and `racy`
to system. The new unit tests are designed from the requirements
(decision table, boundaries), so they see `per_unit` early. The `racy`
failure at unit is different, and is a review question in the reading:
it comes from the **mockist** test that checks the exact calls
`OrderService` makes to the repository. That test sees that the
interaction changed, not that the shop oversells; the race itself is
still visible only to the system test:

```bash
SHOP_SERVICE=racy pytest tests/unit tests/integration -k "not magicmock"   # all pass
SHOP_SERVICE=racy pytest tests/system/test_concurrency_and_performance.py
#   {'sold': 10} != {'sold': 5},  {'stock_left': 4} != {'stock_left': 0}
```
