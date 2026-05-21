import inflect
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from config import xpaths

from FMS.config.css_selector import CSS_SELECTORS

# Initialize the inflect engine
p = inflect.engine()


def add_driver(driver, wait, driver_id):
    # Convert the numeric driver_id to a word (e.g., 1 -> 'one')
    driver_name_suffix = p.number_to_words(driver_id, andword="").replace("-", " ")
    genericdetails = f"driver {driver_name_suffix}"  # Generates names like 'driver one', 'driver two'

    # Generate a unique contact number
    base_contact_number = 12345670
    unique_contact_number = base_contact_number + driver_id
    unique_contact_number = str(unique_contact_number)[-8:]  # Ensures it's 8 digits long

    # Locate and fill in the form fields
    Name = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["driver_name"])))
    Name.send_keys(genericdetails)

    EmployeeID = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["employee_id"])))
    EmployeeID.send_keys(str(driver_id).zfill(3))  # Keeps Employee ID numeric and unique

    BirthDate = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["dateOfBirth"])))
    BirthDate.click()
    SelectBirthDate = wait.until(EC.element_to_be_clickable((By.XPATH, xpaths.selectbirthdate)))
    SelectBirthDate.click()

    JoinedDate = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["joining_date"])))
    JoinedDate.click()
    SelectJoinedDate = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["selectjoiningdate"])))
    SelectJoinedDate.click()

    Salary = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["salary"])))
    Salary.send_keys("50000")

    MaritalStatus = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["marital_status"])))
    MaritalStatus.click()
    SelectMaritalStatus = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["select_maritalstatus"])))
    SelectMaritalStatus.click()

    Gender = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["gender"])))
    Gender.click()
    SelectGender = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["select_gender"])))
    SelectGender.click()

    ContactNumber = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, CSS_SELECTORS["contact_num"])))
    ContactNumber.clear()  # Clear any pre-filled text
    ContactNumber.send_keys(1234567001) # Use the unique contact number

    Email = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["email_address"])))
    Email.send_keys(genericdetails.replace(" ", ".") + "@yopmail.com")  # Generates emails like 'driver.one@example.com'

    Password = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["password"])))
    Password.send_keys("Aa123456@")

    # DriverGroup = wait.until(EC.element_to_be_clickable((By.XPATH, xpaths.xpath_for_DriverGroup)))
    # DriverGroup.click()
    # SelectDriverGroup = wait.until(EC.element_to_be_clickable((By.XPATH, xpaths.select_DriverGroup)))
    # SelectDriverGroup.click()

    POI = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["poi_checkbox"])))
    POI.click()

    time.sleep(4)

    try:
        SaveButton = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["submit_button"])))
        SaveButton.click()
        succesfullOK = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["successful_ok"])))
        succesfullOK.click()
        print(f"Driver form for {genericdetails} submitted successfully.")
    except Exception as e:
        print(f"Failed to submit the Driver form for {genericdetails}: {e}")
        driver.save_screenshot("submit_error.png")
        raise
