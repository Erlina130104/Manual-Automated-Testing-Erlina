import pytest
import time
import random
from selenium.webdriver.common.by import By
from pages.register_page import RegisterPage
from pages.login_page import LoginPage
from pages.product_page import ProductPage

def test_mega_user_journey(driver):
    driver.maximize_window()
    
    # 1. SETUP DATA UNIK
    random_id = random.randint(10000, 99999)
    NEW_EMAIL = f"erlina.mega{random_id}@gmail.com"
    NEW_PASS = "ErlinaMega123!"

    register_page = RegisterPage(driver)
    login_page = LoginPage(driver)
    product_page = ProductPage(driver)

    # --- STEP 1: REGISTER ---
    print(f"\n[STEP 1] Mendaftarkan Akun Mega: {NEW_EMAIL}")
    driver.get("https://practicesoftwaretesting.com/auth/register")
    register_page.register_new_user("Erlina", "SeniorQA", NEW_EMAIL, NEW_PASS)
    print("DEBUG: Menunggu pendaftaran masuk ke sistem...")
    time.sleep(25)

    # --- STEP 2: LOGIN ---
    print(f"[STEP 2] Login dengan Akun Baru...")
    driver.get("https://practicesoftwaretesting.com/auth/login")
    driver.delete_all_cookies()
    driver.refresh()
    time.sleep(5)
    login_page.login(NEW_EMAIL, NEW_PASS)
    time.sleep(10) 

    # --- STEP 3: FILTER & SEARCH (Home) ---
    print("[STEP 3] Navigasi ke Home & Filter Kategori")
    driver.get("https://practicesoftwaretesting.com/")
    time.sleep(5)
    
    # Mencoba Filter Kategori Hand Tools (Contoh tambahan pengujian)
    try:
        filter_checkbox = driver.find_element(By.CSS_SELECTOR, "input[data-test='category-01']")
        driver.execute_script("arguments[0].click();", filter_checkbox)
        print("DEBUG: Filter Hand Tools diaktifkan")
        time.sleep(3)
    except:
        print("DEBUG: Gagal klik filter, lanjut ke search")

    # Search Produk 1
    print("Mencari Produk 1: Hammer")
    product_page.search_product("Hammer")
    time.sleep(3)
    product_page.add_first_product_to_cart()
    print("DEBUG: Hammer masuk keranjang")

    # Kembali ke Home untuk Produk 2
    driver.get("https://practicesoftwaretesting.com/")
    time.sleep(3)
    
    # Search Produk 2
    print("Mencari Produk 2: Pliers")
    product_page.search_product("Pliers")
    time.sleep(3)
    product_page.add_first_product_to_cart()
    print("DEBUG: Pliers masuk keranjang")

    # --- STEP 4: CHECKOUT ---
    print("[STEP 4] Memulai Checkout untuk 2 Produk...")
    product_page.complete_checkout()
    
    # --- STEP 5: VERIFIKASI AKHIR ---
    print("[STEP 5] Verifikasi Pembayaran Sukses")
    time.sleep(5)
    success_msg = "Payment was successful"
    assert success_msg in driver.page_source
    print(f"\n[FINAL SUCCESS] TOTAL MEGA TEST PASSED UNTUK {NEW_EMAIL}!")