from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from .base_page import BasePage


class DropdownPage(BasePage):
    PATH = "/dropdown"

    _dropdown = (By.ID, "dropdown")

    def navigate(self):
        self.driver.get(self.base_url + self.PATH)

    def select_option(self, value):
        select = Select(self.find_element(self._dropdown))
        select.select_by_value(value)

    def get_selected_option(self):
        select = Select(self.find_element(self._dropdown))
        return select.first_selected_option.text
