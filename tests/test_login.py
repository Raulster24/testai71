import pytest

from data import users


@pytest.mark.smoke
@pytest.mark.parametrize(
    "user",
    [users.STANDARD, users.PROBLEM, users.PERFORMANCE_GLITCH],
    ids=lambda u: u.username,
)
def test_valid_users_reach_inventory(login_page, user):
    inventory = login_page.login_as(user)
    assert inventory.is_loaded()
    assert "inventory" in inventory.current_url()


@pytest.mark.smoke
def test_locked_out_user_is_blocked(login_page):
    login_page.login(users.LOCKED_OUT.username, users.LOCKED_OUT.password)
    assert "locked out" in login_page.error_message().lower()


@pytest.mark.parametrize(
    "username, password",
    [
        ("", users.PASSWORD),
        ("standard_user", ""),
        ("ghost_user", "wrong_password"),
    ],
)
def test_invalid_credentials_show_error(login_page, username, password):
    login_page.login(username, password)
    assert login_page.error.is_visible()
