import json
from pathlib import Path

import pytest

SCENARIOS = json.loads((Path(__file__).parents[1] / "data" / "checkout_data.json").read_text())


@pytest.mark.e2e
@pytest.mark.parametrize("scenario", SCENARIOS, ids=[s["customer"]["last_name"] for s in SCENARIOS])
def test_purchase_journey(inventory, scenario):
    for product in scenario["products"]:
        inventory.add_to_cart(product)
    assert inventory.header.cart_count() == len(scenario["products"])

    cart = inventory.header.open_cart()
    for product in scenario["products"]:
        assert cart.contains(product)

    checkout = cart.checkout()
    customer = scenario["customer"]
    checkout.enter_customer_details(
        customer["first_name"], customer["last_name"], customer["postal_code"]
    )
    checkout.finish()
    assert "thank you" in checkout.confirmation_message().lower()
