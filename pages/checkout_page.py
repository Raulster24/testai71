from pages.base_page import BasePage


class CheckoutPage(BasePage):
    PATH = "/checkout-step-one.html"

    def __init__(self, page):
        super().__init__(page)
        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.postal_code = page.locator("#postal-code")
        self.continue_button = page.locator("#continue")
        self.finish_button = page.locator("#finish")
        self.error = page.locator('[data-test="error"]')
        self.summary_total = page.locator(".summary_total_label")
        self.confirmation = page.locator(".complete-header")

    @property
    def ready(self):
        return self.first_name

    def enter_customer_details(self, first_name, last_name, postal_code):
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)
        self.continue_button.click()

    def finish(self):
        self.finish_button.click()

    def error_message(self) -> str:
        return self.error.inner_text()

    def order_total(self) -> str:
        return self.summary_total.inner_text()

    def confirmation_message(self) -> str:
        return self.confirmation.inner_text()
