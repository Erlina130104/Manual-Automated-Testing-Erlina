import pytest
import time
from selenium.webdriver.common.by import By # Kita tambahkan import ini
from pages.login_page import LoginPage

def test_login_invalid_password(driver):
    login_page = LoginPage(driver)
    
    print("\n[NEGATIVE TEST] Login dengan password salah")
    login_page.open()
    
    login_page.slow_type(login_page.EMAIL_INPUT, "erlina.tester@gmail.com")
    login_page.slow_type(login_page.PASSWORD_INPUT, "SalahBanget123!")
    
    login_page.click(login_page.LOGIN_BTN)
    time.sleep(5)
    
    error_message = driver.find_element(By.CSS_SELECTOR, ".alert-danger").text
    assert "Invalid email or password" in error_message
    print(f"[SUCCESS] Pesan error muncul: {error_message}")

def test_login_empty_fields(driver):
    login_page = LoginPage(driver)
    
    print("\n[NEGATIVE TEST] Login dengan field kosong")
    login_page.open()
    
    login_page.click(login_page.LOGIN_BTN)
    time.sleep(3)
    
    assert "required" in driver.page_source.lower()
    print("[SUCCESS] Validasi field kosong berhasil muncul")