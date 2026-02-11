from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    # Locator untuk email dan password
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BTN = (By.CSS_SELECTOR, "input[data-test='login-submit']")

    def open(self):
        self.driver.get("https://practicesoftwaretesting.com/auth/login")

    def login(self, email, password):
        # Kita panggil fungsi dari BasePage
        self.slow_type(self.EMAIL_INPUT, email)
        self.slow_type(self.PASSWORD_INPUT, password)
        # Sekarang LoginPage sudah tahu apa itu press_enter karena mewarisi BasePage
        self.press_enter(self.PASSWORD_INPUT)