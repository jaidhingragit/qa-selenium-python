from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage


class AlertsPage(BasePage):
    PATH = "/javascript_alerts"

    _alert_button = (By.XPATH, "//button[text()='Click for JS Alert']")
    _confirm_button = (By.XPATH, "//button[text()='Click for JS Confirm']")
    _prompt_button = (By.XPATH, "//button[text()='Click for JS Prompt']")
    _result = (By.ID, "result")

    def navigate(self):
        self.driver.get(self.base_url + self.PATH)

    def trigger_alert(self):
        self.click(self._alert_button)

    def trigger_confirm(self):
        self.click(self._confirm_button)

    def trigger_prompt(self, text):
        self.click(self._prompt_button)
        alert = WebDriverWait(self.driver, 10).until(EC.alert_is_present())
        alert.send_keys(text)
        alert.accept()

    def accept_alert(self):
        WebDriverWait(self.driver, 10).until(EC.alert_is_present()).accept()

    def dismiss_alert(self):
        WebDriverWait(self.driver, 10).until(EC.alert_is_present()).dismiss()

    def get_result_text(self):
        return self.get_text(self._result)
