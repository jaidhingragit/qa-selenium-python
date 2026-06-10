import pytest
from pages.checkboxes_page import CheckboxesPage


@pytest.fixture
def checkboxes_page(driver, base_url):
    page = CheckboxesPage(driver, base_url)
    page.navigate()
    return page


def test_checkbox_1_initially_unchecked(checkboxes_page):
    assert not checkboxes_page.is_checked(0)


def test_checkbox_2_initially_checked(checkboxes_page):
    assert checkboxes_page.is_checked(1)


def test_check_checkbox_1(checkboxes_page):
    checkboxes_page.check(0)
    assert checkboxes_page.is_checked(0)


def test_uncheck_checkbox_2(checkboxes_page):
    checkboxes_page.uncheck(1)
    assert not checkboxes_page.is_checked(1)


def test_both_checkboxes_checked(checkboxes_page):
    checkboxes_page.check(0)
    checkboxes_page.check(1)
    assert checkboxes_page.is_checked(0)
    assert checkboxes_page.is_checked(1)
