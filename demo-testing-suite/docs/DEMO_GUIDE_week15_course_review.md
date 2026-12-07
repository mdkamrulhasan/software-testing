# Demo Guide — Week 15: Course Review

Companion to the reading *Course Review: One Shop, Every Level, Every
Technique*. Code: `demos/course_review/` (see its `README.md`).
**Run every command from that folder.**

```bash
cd demos/course_review
pip install -r ../../requirements.txt
pytest -q                        # 129 passed, ~11 s
```

Hand out `reading_materials/w15_course_review_cheatsheet.pdf` (two pages; every command below, with its expected result).

The review follows the reading's order: Part 0 (map), Part I top-down
through the levels, Part II the design techniques on one function,
Part III back up to the pipeline. Each block below is one live demo;
**ask the class to predict the result before you press Enter.**

## Part 0 — The fault that every old test misses

```bash
git diff --no-index shop/pricing.py shop/pricing_boundary.py   # one character: < vs <=
SHOP_COUPONS=boundary pytest tests/unit/test_pricing.py tests/integration tests/contract -k "not pairwise" -q   # 28 passed
SHOP_COUPONS=boundary pytest -m system -n auto -q                                             # 23 passed
SHOP_COUPONS=boundary pytest tests/acceptance -k "not CARD-4" -n auto -q                      # 16 passed
```

All 67 pre-review tests pass. Ask: fault, error, or failure — which one
does each of those tests never trigger? (Reach yes, infect no.)

## Part I — Down the levels

| Level | Command | Point to make |
|---|---|---|
| Acceptance | `SHOP_COUPONS=boundary pytest -m acceptance -q` | the new "exactly $10.00" example fails: an agreed example is an oracle |
| System | `SHOP_SERVICE=racy pytest tests/system/test_concurrency_and_performance.py -q` | 10 sold out of 5; only a running, multi-threaded shop shows it |
| Integration | `SHOP_PAYMENTS=dollars pytest tests/integration -q` | 12 failed: the fake PayFast enforces cents |
| Contract | `SHOP_PAYMENTS=dollars pytest tests/contract/test_shop_consumer.py -q` | "expected integer like 2500, got '25.00'" |
| Doubles | `SHOP_PAYMENTS=dollars pytest tests/unit/test_payment_client_mocked.py -q` | 2 passed: a mock agrees with its author |
| Doubles | `SHOP_SERVICE=racy pytest tests/unit -q` | 1 failed — the mockist test, for the wrong reason; discuss classical vs. mockist |
| TDD | `pytest tests/unit/test_status.py -v` | read the three cycles top to bottom; then the 12-cell state table |

## Part II — Choosing the tests

```bash
pytest tests/unit/test_validate_order.py -v                      # EP/BVA ids read as a partition diagram
SHOP_COUPONS=boundary pytest tests/unit/test_pricing_blackbox.py -q --tb=short
SHOP_COUPONS=per_unit pytest tests/unit/test_pricing_blackbox.py -q   # R3 of the decision table
SHOP_COUPONS=per_unit pytest tests/integration/test_checkout_pairwise.py -q   # row 7

for i in $(seq 1 10); do SHOP_COUPONS=boundary pytest -q -p no:cacheprovider \
  tests/unit/test_pricing_blackbox.py -k adds_up --hypothesis-seed=$i | tail -1; done
#   about 2 of 10 fail: random inputs rarely land on exactly 1000 cents
rm -rf .hypothesis      # otherwise the found example is replayed on every later run

pytest tests/unit/test_pricing_whitebox.py -k "not p1" --cov=shop.pricing --cov-branch --cov-report=term-missing
#   0 statements missed, 18->28 branch missed: statement vs. branch coverage
pytest tests/unit/test_pricing.py --cov=shop.pricing --cov-branch --cov-report=term-missing
#   100%; then:
SHOP_COUPONS=boundary pytest tests/unit/test_pricing.py -q      # 8 passed: 100% coverage, defect missed
```

## Part III — Which stage catches which defect

```bash
python pipeline.py
for v in SHOP_COUPONS=boundary SHOP_COUPONS=per_unit SHOP_PAYMENTS=dollars \
         SHOP_PAYMENTS=no_idempotency SHOP_SERVICE=racy; do
  echo "== $v"; env $v python pipeline.py | tail -9; done
```

Expected: boundary, per_unit, no_idempotency, racy fail at **unit**;
dollars at **integration**. Compare with Week 13 (per_unit reached
acceptance; racy reached system) and ask why the review's unit tests
see more — and why the racy unit failure is not evidence that a unit
test understood the race.

## Timing (75-minute session)

Part 0: 10 min · Part I: 25 min · Part II: 25 min · Part III: 10 min ·
practice questions: 5 min (assign the rest).
