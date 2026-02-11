import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture
def driver():
    """
    Fixture untuk inisialisasi WebDriver.
    Mengatur lifecycle browser dari Setup hingga Teardown.
    """
    
    # Setup: Konfigurasi ChromeDriver dan optimasi tampilan window
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    
    # Yield: Menyerahkan instance driver ke test case untuk eksekusi
    yield driver 
    
    # Teardown: Membersihkan sesi browser untuk mencegah memory leak
    driver.quit()   