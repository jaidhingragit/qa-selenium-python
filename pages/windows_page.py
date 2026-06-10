from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage


class WindowsPage(BasePage):
    PATH = "/windows"

    _new_window_link = (By.LINK_TEXT, "Click Here")
    _new_window_heading = (By.TAG_NAME, "h3")

    def navigate(self):
        self.driver.get(self.base_url + self.PATH)
        self._main_window = self.driver.current_window_handle

    def click_new_window(self):
        self._main_window = self.driver.current_window_handle
        self.click(self._new_window_link)

    def switch_to_new_window(self):
        WebDriverWait(self.driver, 10).until(EC.number_of_windows_to_be(2))
        for handle in self.driver.window_handles:
            if handle != self._main_window:
                self.driver.switch_to.window(handle)
                break

    def get_new_window_text(self):
        return self.get_text(self._new_window_heading)

    def close_and_switch_back(self):
        self.driver.close()
        self.driver.switch_to.window(self._main_window)
