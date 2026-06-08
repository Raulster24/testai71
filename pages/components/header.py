from playwright.sync_api import Page


class Header:
    def __init__(self, page: Page):
        self.page = page
        self.cart_link = page.locator(".shopping_cart_link")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.menu_button = page.locator("#react-burger-menu-btn")
        self.logout_link = page.locator("#logout_sidebar_link")

    def cart_count(self) -> int:
        if self.cart_badge.count() == 0:
            return 0
        return int(self.cart_badge.inner_text())

    def open_cart(self):
        self.cart_link.click()
        from pages.cart_page import CartPage
        return CartPage(self.page)

    def logout(self):
        self.menu_button.click()
        self.logout_link.click()
        from pages.login_page import LoginPage
        return LoginPage(self.page)
