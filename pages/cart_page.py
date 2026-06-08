from pages.base_page import BasePage
from pages.components.header import Header


class CartPage(BasePage):
    PATH = "/cart.html"

    def __init__(self, page):
        super().__init__(page)
        self.header = Header(page)
        self.items = page.locator(".cart_item")
        self.checkout_button = page.locator("#checkout")
        self.continue_shopping = page.locator("#continue-shopping")

    @property
    def ready(self):
        return self.checkout_button

    def item_names(self):
        return self.page.locator(".cart_item .inventory_item_name").all_inner_texts()

    def contains(self, product_name) -> bool:
        return product_name in self.item_names()

    def remove(self, product_name):
        self.items.filter(has_text=product_name).get_by_role("button", name="Remove").click()

    def checkout(self):
        self.checkout_button.click()
        from pages.checkout_page import CheckoutPage
        return CheckoutPage(self.page)
