import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os
import datetime

@pytest.fixture(scope="function")
def driver():
    """Fixture que proporciona el driver de Selenium"""
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    
    driver.get("http://localhost:5000")
    
    yield driver
    
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook para tomar captura en caso de fallo"""
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        if "driver" in item.fixturenames:
            driver = item.funcargs["driver"]
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screenshots/failure_{item.name}_{timestamp}.png"
            
            if not os.path.exists("screenshots"):
                os.makedirs("screenshots")
            
            driver.save_screenshot(filename)
            print(f"\nCaptura de error guardada: {filename}")

def pytest_configure(config):
    """Configuración para el reporte HTML"""
    os.makedirs("reports", exist_ok=True)
    os.makedirs("screenshots", exist_ok=True)
