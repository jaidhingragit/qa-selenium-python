import pytest
from pages.login_page import LoginPage
from fixtures.test_data import VALID_USERNAME, VALID_PASSWORD


@pytest.fixture
def login_page(driver, base_url):
    page = LoginPage(driver, base_url)
    page.navigate()
    return page


def test_valid_login(login_page):
    login_page.login(VALID_USERNAME, VALID_PASSWORD)
    assert login_page.is_logged_in(), "Logout button not found after valid login"


def test_invalid_username(login_page):
    login_page.login("wronguser", VALID_PASSWORD)
    msg = login_page.get_error_message()
    assert "Your username is invalid" in msg


def test_invalid_password(login_page):
    login_page.login(VALID_USERNAME, "wrongpassword")
    msg = login_page.get_error_message()
    assert "Your password is invalid" in msg


def test_empty_credentials(login_page):
    login_page.login("", "")
    msg = login_page.get_error_message()
    assert "Your username is invalid" in msg


def test_logout(login_page):
    login_page.login(VALID_USERNAME, VALID_PASSWORD)
    assert login_page.is_logged_in()
    login_page.logout()
    assert not login_page.is_logged_in(), "Still logged in after logout"
    assert "/login" in login_page.driver.current_url
