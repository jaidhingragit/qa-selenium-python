import pytest
from pages.drag_drop_page import DragDropPage


@pytest.fixture
def drag_drop_page(driver, base_url):
    page = DragDropPage(driver, base_url)
    page.navigate()
    return page


def test_drag_a_to_b(drag_drop_page):
    initial_a = drag_drop_page.get_column_a_text()
    drag_drop_page.drag_and_drop()
    assert drag_drop_page.get_column_a_text() != initial_a or \
        drag_drop_page.get_column_b_text() != initial_a, \
        "Column headers should change after drag-and-drop"


def test_columns_swap_after_drag(drag_drop_page):
    before_a = drag_drop_page.get_column_a_text()
    before_b = drag_drop_page.get_column_b_text()
    drag_drop_page.drag_and_drop()
    after_a = drag_drop_page.get_column_a_text()
    after_b = drag_drop_page.get_column_b_text()
    assert after_a == before_b, f"Column A should now show '{before_b}', got '{after_a}'"
    assert after_b == before_a, f"Column B should now show '{before_a}', got '{after_b}'"
