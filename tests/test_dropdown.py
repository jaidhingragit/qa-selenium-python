import pytest
from pages.dropdown_page import DropdownPage
from fixtures.test_data import DROPDOWN_OPTIONS, DROPDOWN_DEFAULT_TEXT


@pytest.fixture
def dropdown_page(driver, base_url):
    page = DropdownPage(driver, base_url)
    page.navigate()
    return page


def test_default_option(dropdown_page):
    assert dropdown_page.get_selected_option() == DROPDOWN_DEFAULT_TEXT


def test_select_option_1(dropdown_page):
    dropdown_page.select_option("1")
    assert dropdown_page.get_selected_option() == DROPDOWN_OPTIONS["1"]


def test_select_option_2(dropdown_page):
    dropdown_page.select_option("2")
    assert dropdown_page.get_selected_option() == DROPDOWN_OPTIONS["2"]
