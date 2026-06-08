def test_added_product_appears_in_cart(inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    cart = inventory.header.open_cart()
    assert cart.contains("Sauce Labs Backpack")


def test_removing_product_empties_the_cart(inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    cart = inventory.header.open_cart()
    cart.remove("Sauce Labs Backpack")
    assert not cart.contains("Sauce Labs Backpack")
    assert cart.header.cart_count() == 0
