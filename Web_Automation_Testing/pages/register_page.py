from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import Select
import time

class RegisterPage(BasePage):
    FIRST_NAME = (By.ID, "first_name")
    LAST_NAME = (By.ID, "last_name")
    DOB = (By.ID, "dob")
    ADDRESS = (By.ID, "street")
    POSTCODE = (By.ID, "postal_code")
    CITY = (By.ID, "city")
    STATE = (By.ID, "state")
    COUNTRY = (By.ID, "country")
    PHONE = (By.ID, "phone")
    EMAIL = (By.ID, "email")
    PASSWORD = (By.ID, "password")
    REGISTER_BTN = (By.CSS_SELECTOR, "button[data-test='register-submit']")

    def register_new_user(self, first, last, email, password):
        self.slow_type(self.FIRST_NAME, first)
        self.slow_type(self.LAST_NAME, last)
        self.slow_type(self.DOB, "1995-12-12")
        self.slow_type(self.ADDRESS, "Street No 123 Testing")
        self.slow_type(self.POSTCODE, "54321")
        self.slow_type(self.CITY, "Jakarta")
        self.slow_type(self.STATE, "Jakarta")
        
        select = Select(self.find(self.COUNTRY))
        select.select_by_value("ID")
        
        self.slow_type(self.PHONE, "081299991111")
        self.slow_type(self.EMAIL, email)
        self.slow_type(self.PASSWORD, password)
        
        # Scroll dan klik
        btn = self.find(self.REGISTER_BTN)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
        time.sleep(1)
        btn.click()