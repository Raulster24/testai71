from pages.base_page import BasePage
from pages.components.header import Header


class InventoryPage(BasePage):
    PATH = "/inventory.html"

    def __init__(self, page):
        super().__init__(page)
        self.header = Header(page)
        self.title = page.locator(".title")
        self.items = page.locator(".inventory_item")
        self.sort_dropdown = page.locator(".product_sort_container")

    @property
    def ready(self):
        return self.title

    def item_count(self) -> int:
        return self.items.count()

    def product_names(self):
        return self.page.locator(".inventory_item_name").all_inner_texts()

    def product_prices(self):
        prices = self.page.locator(".inventory_item_price").all_inner_texts()
        return [float(p.replace("$", "")) for p in prices]

    def sort_by(self, label):
        self.sort_dropdown.select_option(label=label)

    def add_to_cart(self, product_name):
        self._card(product_name).get_by_role("button", name="Add to cart").click()

    def remove_from_cart(self, product_name):
        self._card(product_name).get_by_role("button", name="Remove").click()

    def _card(self, product_name):
        return self.items.filter(has_text=product_name)
