from selenium.webdriver.common.by import By
from .base_page import BasePage


class CheckboxesPage(BasePage):
    PATH = "/checkboxes"

    _checkboxes = (By.CSS_SELECTOR, "form#checkboxes input[type='checkbox']")

    def navigate(self):
        self.driver.get(self.base_url + self.PATH)

    def _get_checkbox(self, index):
        return self.find_elements(self._checkboxes)[index]

    def check(self, index):
        cb = self._get_checkbox(index)
        if not cb.is_selected():
            cb.click()

    def uncheck(self, index):
        cb = self._get_checkbox(index)
        if cb.is_selected():
            cb.click()

    def is_checked(self, index):
        return self._get_checkbox(index).is_selected()
