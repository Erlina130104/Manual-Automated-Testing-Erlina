from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 25)

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def slow_type(self, locator, text):
        element = self.find(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element.clear()
        for char in text:
            element.send_keys(char)
            time.sleep(0.05)

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", element)

    def press_enter(self, locator):
        element = self.find(locator)
        element.send_keys(Keys.ENTER)