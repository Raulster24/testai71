import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from data import users


@pytest.fixture
def login_page(page) -> LoginPage:
    return LoginPage(page).open()


@pytest.fixture
def inventory(login_page) -> InventoryPage:
    return login_page.login_as(users.STANDARD)
