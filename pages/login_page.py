from selenium.webdriver.common.by import By
from .base_page import BasePage


class LoginPage(BasePage):
    PATH = "/login"

    _username_input = (By.ID, "username")
    _password_input = (By.ID, "password")
    _login_button = (By.CSS_SELECTOR, "button[type='submit']")
    _flash_message = (By.ID, "flash")
    _logout_button = (By.CSS_SELECTOR, "a.button.secondary.radius")

    def navigate(self):
        self.driver.get(self.base_url + self.PATH)

    def login(self, username, password):
        self.type_text(self._username_input, username)
        self.type_text(self._password_input, password)
        self.click(self._login_button)

    def get_flash_message(self):
        return self.get_text(self._flash_message)

    def get_error_message(self):
        return self.get_flash_message()

    def is_logged_in(self):
        return self.is_element_present(self._logout_button)

    def logout(self):
        self.click(self._logout_button)
