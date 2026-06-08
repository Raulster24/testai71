from pages.base_page import BasePage
from data.users import User


class LoginPage(BasePage):
    PATH = "/"

    def __init__(self, page):
        super().__init__(page)
        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error = page.locator('[data-test="error"]')

    @property
    def ready(self):
        return self.login_button

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()

    def login_as(self, user: User):
        self.login(user.username, user.password)
        from pages.inventory_page import InventoryPage
        return InventoryPage(self.page)

    def error_message(self) -> str:
        return self.error.inner_text()
