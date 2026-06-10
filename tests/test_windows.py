import pytest
from pages.windows_page import WindowsPage
from fixtures.test_data import NEW_WINDOW_TEXT


@pytest.fixture
def windows_page(driver, base_url):
    page = WindowsPage(driver, base_url)
    page.navigate()
    return page


def test_new_window_opens(windows_page):
    initial_handles = len(windows_page.driver.window_handles)
    windows_page.click_new_window()
    windows_page.switch_to_new_window()
    assert len(windows_page.driver.window_handles) == initial_handles + 1


def test_new_window_has_correct_text(windows_page):
    windows_page.click_new_window()
    windows_page.switch_to_new_window()
    assert windows_page.get_new_window_text() == NEW_WINDOW_TEXT


def test_switch_back_to_main_window(windows_page):
    main_handle = windows_page.driver.current_window_handle
    windows_page.click_new_window()
    windows_page.switch_to_new_window()
    windows_page.close_and_switch_back()
    assert windows_page.driver.current_window_handle == main_handle
    assert len(windows_page.driver.window_handles) == 1


def test_main_window_title_unchanged(windows_page):
    original_title = windows_page.driver.title
    windows_page.click_new_window()
    windows_page.switch_to_new_window()
    windows_page.close_and_switch_back()
    assert windows_page.driver.title == original_title
