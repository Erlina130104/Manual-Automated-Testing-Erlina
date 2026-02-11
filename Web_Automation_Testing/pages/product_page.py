from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class ProductPage(BasePage):
    SEARCH_INPUT = (By.ID, "search-query")
    SEARCH_BTN = (By.CSS_SELECTOR, "button[data-test='search-submit']")
    PRODUCT_LINK = (By.CSS_SELECTOR, ".card-title") # Link produk pertama
    ADD_TO_CART = (By.ID, "btn-add-to-cart")
    CART_ICON = (By.CSS_SELECTOR, "a[data-test='nav-cart']")
    PROCEED_1 = (By.CSS_SELECTOR, "button[data-test='proceed-1']")
    PROCEED_2 = (By.CSS_SELECTOR, "button[data-test='proceed-2']")
    PROCEED_3 = (By.CSS_SELECTOR, "button[data-test='proceed-3']")
    PAYMENT_METHOD = (By.ID, "payment-method")
    FINISH_BTN = (By.CSS_SELECTOR, "button[data-test='finish']")

    def search_product(self, product_name):
        self.slow_type(self.SEARCH_INPUT, product_name)
        self.click(self.SEARCH_BTN)

    def add_first_product_to_cart(self):
        self.click(self.PRODUCT_LINK)
        time.sleep(2)
        self.click(self.ADD_TO_CART)
        time.sleep(2)
        self.click(self.CART_ICON)

    def complete_checkout(self):
        # Step 1: Cart Summary
        self.click(self.PROCEED_1)
        # Step 2: Sign In (Sudah login, jadi langsung lanjut)
        self.click(self.PROCEED_2)
        # Step 3: Address
        self.click(self.PROCEED_3)
        # Step 4: Payment
        from selenium.webdriver.support.ui import Select
        select = Select(self.find(self.PAYMENT_METHOD))
        select.select_by_value("cash-on-delivery")
        self.click(self.FINISH_BTN)