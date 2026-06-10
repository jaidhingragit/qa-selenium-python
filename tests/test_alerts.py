import pytest
from pages.alerts_page import AlertsPage
from fixtures.test_data import PROMPT_INPUT_TEXT, RESULT_MESSAGES


@pytest.fixture
def alerts_page(driver, base_url):
    page = AlertsPage(driver, base_url)
    page.navigate()
    return page


def test_js_alert_accept(alerts_page):
    alerts_page.trigger_alert()
    alerts_page.accept_alert()
    assert RESULT_MESSAGES["alert_accepted"] in alerts_page.get_result_text()


def test_js_confirm_accept(alerts_page):
    alerts_page.trigger_confirm()
    alerts_page.accept_alert()
    assert RESULT_MESSAGES["confirm_accepted"] in alerts_page.get_result_text()


def test_js_confirm_dismiss(alerts_page):
    alerts_page.trigger_confirm()
    alerts_page.dismiss_alert()
    assert RESULT_MESSAGES["confirm_dismissed"] in alerts_page.get_result_text()


def test_js_prompt_with_text(alerts_page):
    alerts_page.trigger_prompt(PROMPT_INPUT_TEXT)
    assert RESULT_MESSAGES["prompt_accepted"] in alerts_page.get_result_text()


def test_alert_result_message(alerts_page):
    alerts_page.trigger_alert()
    alerts_page.accept_alert()
    result = alerts_page.get_result_text()
    assert result, "Result message should not be empty after accepting alert"
