from playwright.sync_api import Locator, Page


class BasePage:
    PATH = ""

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto(self.PATH)
        return self

    @property
    def ready(self) -> Locator:
        raise NotImplementedError

    def is_loaded(self) -> bool:
        return self.ready.is_visible()

    def current_url(self) -> str:
        return self.page.url
