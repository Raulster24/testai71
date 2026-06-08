import pytest

EXPECTED_PRODUCT_COUNT = 6


@pytest.mark.smoke
def test_inventory_lists_all_products(inventory):
    assert inventory.item_count() == EXPECTED_PRODUCT_COUNT


def test_sort_by_price_low_to_high(inventory):
    inventory.sort_by("Price (low to high)")
    prices = inventory.product_prices()
    assert prices == sorted(prices)


def test_sort_by_name_z_to_a(inventory):
    inventory.sort_by("Name (Z to A)")
    names = inventory.product_names()
    assert names == sorted(names, reverse=True)


def test_adding_product_updates_cart_badge(inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    assert inventory.header.cart_count() == 1
