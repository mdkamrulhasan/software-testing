"""Pairwise testing of checkout (Weeks 8-9), finished on the shop for the
Week 15 review: this time every row has an expected result.

Four factors of an order, and their values:

    coupon:    none, SAVE10, FLAT5        (3)
    product:   MUG $12.50, STICKER $3.00  (2)
    quantity:  1, 4                       (2)
    card:      accepted, declined         (2)

All combinations: 3 x 2 x 2 x 2 = 24 tests. Every PAIR of values (30
pairs) is covered by the 7 rows below, generated with allpairspy:

    from allpairspy import AllPairs
    AllPairs([[None, "SAVE10", "FLAT5"], ["MUG", "STICKER"], [1, 4],
              ["accepted", "declined"]])

The expected results come from the user stories (US-2, US-3), worked
out by hand -- not from running the code. Row 3 shows a limit of
pairwise testing: FLAT5 on a $3.00 order is refused before the card is
ever charged, so that row's pairs with "declined" are covered on paper
only. Rows 4, 5 and 6 cover the same pairs for real.
"""

import pytest

HEADERS = {"X-API-Key": "shop-key"}


@pytest.mark.parametrize("coupon, sku, quantity, card, status, charged", [
    #  coupon    sku        qty  card        HTTP  charged (cents)
    (None,     "MUG",     1, "accepted", 201, [1250]),   # 1  no coupon
    ("SAVE10", "STICKER", 4, "accepted", 201, [1080]),   # 2  1200 - 120
    ("FLAT5",  "STICKER", 1, "declined", 400, []),       # 3  $3.00 < $10.00: card never tried
    ("FLAT5",  "MUG",     4, "declined", 402, []),       # 4  5000 - 500, declined
    ("SAVE10", "MUG",     1, "declined", 402, []),       # 5
    (None,     "STICKER", 4, "declined", 402, []),       # 6
    ("FLAT5",  "STICKER", 4, "accepted", 201, [700]),    # 7  1200 - 500 (US-3.3: the ORDER)
], ids=[f"row{i}" for i in range(1, 8)])
def test_checkout_pairwise(client, provider, coupon, sku, quantity, card, status, charged):
    if card == "declined":
        provider.config["MODE"] = "decline"
    body = {"sku": sku, "quantity": quantity, "customer_email": "ana@example.com"}
    if coupon:
        body["coupon"] = coupon

    response = client.post("/orders", json=body, headers=HEADERS)

    assert response.status_code == status
    assert [c["amount"] for c in provider.charges] == charged
