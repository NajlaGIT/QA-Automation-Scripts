import inflect
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from config import xpaths

from FMS.config.css_selector import CSS_SELECTORS


def add_allocation(driver, wait, allocation_id):

    # Locate and fill in the form fields
    vehicle_dropdown = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, CSS_SELECTORS["vehicle_dropdown"])))
    vehicle_dropdown.click()
    selectVehicle = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["select_Vehicle"])))
    selectVehicle.click()

    driverDropdown = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, CSS_SELECTORS["Driver_Dropdown"])))
    driverDropdown.click()
    selectDriver = wait.until(EC.element_located_to_be_selected((By.CSS_SELECTOR, CSS_SELECTORS["choose_driver"])))
    # # Interact with an item (e.g., clicking the first one)
    selectDriver.click()

    startDate = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, CSS_SELECTORS["start_date"])))
    startDate.click()
    select_startdate = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["select_startdate"])))
    select_startdate.click()

    # Calculate the target end date
    current_day_element = driver.find_element(By.CSS_SELECTOR, CSS_SELECTORS["select_startdate"])
    current_day = int(current_day_element.text)  # Get the selected start day as an integer
    target_day = current_day + 10  # Add 10 days

    # Select End Date
    endDate = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["end_date"])))
    endDate.click()

    try:
        # Attempt to select the target day in the current month
        target_date_selector = f"//td/a[text()='{target_day}']"
        select_enddate = wait.until(EC.element_to_be_clickable((By.XPATH, target_date_selector)))
        select_enddate.click()
    except:
        # If not found, navigate to the next month and select the target day
        next_month_button = driver.find_element(By.CSS_SELECTOR, ".ui-datepicker-next")  # Update selector as needed
        next_month_button.click()
        select_enddate = wait.until(EC.element_to_be_clickable((By.XPATH, target_date_selector)))
        select_enddate.click()

    time.sleep(4)

    try:
        SaveButton = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["submit_button"])))
        SaveButton.click()
        succesfullOK = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["successful_ok"])))
        succesfullOK.click()
        print(f"Allocation added successfully.")
    except Exception as e:
        print(f"Failed to submit the driver to vehicle allocation: {e}")
        driver.save_screenshot("submit_error.png")
        raise
