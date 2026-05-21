import inflect
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from config import xpaths
from FMS.config.css_selector import CSS_SELECTORS

def assign_route(driver, wait, dispatch_id):

    # Locate and fill in the form fields
    RouteDropdown = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, CSS_SELECTORS["Route_Dropdown"])))
    RouteDropdown.click()
    time.sleep(2)

    Select_Route = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["select_route"])))
    Select_Route.click()
    time.sleep(2)

    Select_Date = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["selectDate"])))
    Select_Date.click()

    current_day = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["todaydate"])))
    current_day.click()

    time.sleep(4)

    try:
        SaveButton = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["submit_button"])))
        SaveButton.click()
        succesfullOK = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["successful_ok"])))
        succesfullOK.click()
        print(f"Route associated to vehicle successfully.")
    except Exception as e:
        print(f"Failed to assign route")
        driver.save_screenshot("submit_error.png")
        raise
