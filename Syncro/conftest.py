# Syncro/Test/conftest.py

import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from chromedriver_autoinstaller import install as install_chromedriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from Syncro.config import xpath

@pytest.fixture(scope="module")
def setup_driver():
    chromedriver_path = install_chromedriver()
    service = ChromeService(executable_path=chromedriver_path)
    driver = webdriver.Chrome(service=service)
    driver.get(xpath.URL)
    driver.maximize_window()
    yield driver
    driver.quit()

def select_time(driver, hour_val, minute_val, am_pm_val, is_start_time=True, timeout=10):
    def scroll_and_click(xpath_expr, label):
        with allure.step(f"Select {label}: {xpath_expr}"):
            el = WebDriverWait(driver, timeout).until(
                EC.presence_of_element_located((By.XPATH, xpath_expr))
            )
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
            WebDriverWait(driver, timeout).until(EC.element_to_be_clickable((By.XPATH, xpath_expr)))
            el.click()

    if is_start_time:
        hour_xpath = f"/html/body/app-root/app-main-dashboard/div/div/div[2]/app-services/app-staff-form-modal/div[3]/div/div[2]/app-custom-timepicker/div/div/div/div[1]"
        minute_xpath = f"/html/body/app-root/app-main-dashboard/div/div/div[2]/app-services/app-staff-form-modal/div[3]/div/div[2]/app-custom-timepicker/div/div/div/div[2]"
        am_pm_xpath = f"/html/body/app-root/app-main-dashboard/div/div/div[2]/app-services/app-staff-form-modal/div[3]/div/div[2]/app-custom-timepicker/div/div/div/div[3]"
    else:
        hour_xpath = f"/html/body/app-root/app-main-dashboard/div/div/div[2]/app-services/app-staff-form-modal/div[3]/div/div[3]/app-custom-timepicker/div/div/div/div[1]"
        minute_xpath = f"/html/body/app-root/app-main-dashboard/div/div/div[2]/app-services/app-staff-form-modal/div[3]/div/div[3]/app-custom-timepicker/div/div/div/div[2]"
        am_pm_xpath = f"/html/body/app-root/app-main-dashboard/div/div/div[2]/app-services/app-staff-form-modal/div[3]/div/div[3]/app-custom-timepicker/div/div/div/div[3]"

    scroll_and_click(hour_xpath, f"hour {hour_val}")
    scroll_and_click(minute_xpath, f"minute {minute_val}")
    scroll_and_click(am_pm_xpath, f"{am_pm_val}")
