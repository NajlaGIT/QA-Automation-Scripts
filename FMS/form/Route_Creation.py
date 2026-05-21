import inflect
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from config import xpaths

from FMS.config.css_selector import CSS_SELECTORS

def add_route(driver, wait, route_id):
    genericdetails = "Route" + str(route_id)

    # Locate and fill in the form fields
    Routename = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, CSS_SELECTORS["routename"])))
    Routename.send_keys(genericdetails)

    Trafficawareness = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["traffic awareness_dropdown"])))
    Trafficawareness.click()

    SelectTrafficawareness = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["select_Trafficawareness"])))
    SelectTrafficawareness.click()

    Orign = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["orign"])))
    Orign.send_keys("Islamabad, Pakistan")
    time.sleep(4)

    Orign.send_keys(Keys.ARROW_DOWN)
    Orign.send_keys(Keys.ENTER)

    destination = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["destination"])))
    destination.send_keys("Wah Cantt, Pakistan")

    time.sleep(4)

    destination.send_keys(Keys.ARROW_DOWN)
    destination.send_keys(Keys.ENTER)


    # addstop_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["addstop"])))
    # addstop_button.click()
    #
    # stop1 = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["stop1"])))
    # stop1.send_keys("26No Chungi MetroBus station, G-14, Islamabad, Pakistan")

    time.sleep(4)

    calculateroute = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["calculateroute"])))
    calculateroute.click()

    time.sleep(4)

    try:
        SaveButton = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["submit_button"])))
        SaveButton.click()
        succesfullOK = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["successful_ok"])))
        succesfullOK.click()
        print(f"Route for {genericdetails} submitted successfully.")
    except Exception as e:
        print(f"Failed to submit the Route for {genericdetails}: {e}")
        driver.save_screenshot("submit_error.png")
        raise
