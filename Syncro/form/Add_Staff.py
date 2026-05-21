import time
import random
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from Syncro.config import xpath
from Syncro.config.css_selectors import CSS_SELECTORS
from Syncro.config.doctor_data import doctors_data
from Syncro.conftest import select_time


DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
TIMES = TIMES = [
    "09:00 AM", "09:30 AM", "10:00 AM", "10:30 AM", "11:00 AM",
    "11:30 AM", "12:00 PM", "12:30 PM", "01:00 PM", "01:30 PM",
    "02:00 PM", "02:30 PM", "03:00 PM", "03:30 PM", "04:00 PM", "04:30 PM", "05:00 PM"
]


@allure.feature('Add Staff')
@allure.story('Verify adding new staff')
def _addnewstaff(setup_driver):
    driver = setup_driver
    used_names = set()

    # ✅ Open the form ONCE before the loop
    with allure.step('Initial click on New staff Button'):
        from Syncro.Test.test_syncro import click_menu_option_and_wait
        click_menu_option_and_wait(driver, By.XPATH, xpath.New_Staff)
        print("✅TC-010: Staff Form appeared successfully")

    for staff in doctors_data:
        if staff["name"] in used_names:
            continue

        used_names.add(staff["name"])
        with allure.step('enter staff name'):
            StaffName = click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["Staff Name"])
            StaffName.send_keys(staff["name"])

        with allure.step('enter staff email'):
            StaffEmail = click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["Staff Email"])
            StaffEmail.send_keys(staff["email"])

        with allure.step('enter Bio/Description'):
            Bio = click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["Bio/Description"])
            Bio.send_keys(staff["bio"])
            time.sleep(2)

        with allure.step('Enter appointment per day'):
            element = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, CSS_SELECTORS["appoint/day"])))
            element.send_keys(str(random.randint(1, 10)))

        with allure.step('Add Phone number'):
            phone = click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["phone num"])
            phone.send_keys(staff["phone"])

        with allure.step('Add working hours'):
            click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["working hours"])
            selected_days = random.sample(DAYS, 2)

            for day in selected_days:
                # Random time with end > start
                start_index = random.randint(0, len(TIMES) - 3)
                start_time = TIMES[start_index]
                end_time = random.choice(TIMES[start_index + 1:])

                # Select Day
                Select(driver.find_element(By.XPATH, xpath.select_day)).select_by_visible_text(day)

                # Click the Start Time Picker
                click_menu_option_and_wait(driver, By.XPATH, xpath.select_starttime)
                # Split and call helper
                hour, minute_ampm = start_time.split(":")
                minute, am_pm = minute_ampm.split(" ")
                # For start time
                time.sleep(2)
                select_time(driver, hour.zfill(2), minute.zfill(2), am_pm, is_start_time=True)
                click_menu_option_and_wait(driver, By.XPATH, xpath.select_starttime)
                time.sleep(2)

                # Click the End Time Picker
                click_menu_option_and_wait(driver, By.XPATH, xpath.select_endtime)
                # Split and call helper
                hour, minute_ampm = end_time.split(":")
                minute, am_pm = minute_ampm.split(" ")
                # For end time
                time.sleep(2)
                select_time(driver, hour.zfill(2), minute.zfill(2), am_pm, is_start_time=False)
                click_menu_option_and_wait(driver, By.XPATH, xpath.select_endtime)
                time.sleep(2)

        # Click Add Slot button
        with allure.step("Click 'Add Slot' and wait for dropdown to reappear"):
            add_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, xpath.Add_button)))
            add_button.click()
            print(f"✅working hours added successfully")
        time.sleep(10)

        scroll_container = CSS_SELECTORS["scroll_container"]
        scroll_script = """
            const el = document.querySelector(arguments[0]);
            if (el) {
                el.scrollTop = el.scrollHeight;
            }
        """
        driver.execute_script(scroll_script, scroll_container)

        with allure.step('Allocate Service'):
            # Click the service dropdown
            service_dropdown = click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["service dropdown"])
            service_dropdown.click()

            # Wait for options to be present
            WebDriverWait(driver, 10).until(
                EC.presence_of_all_elements_located((By.XPATH, "//ng-dropdown-panel//div[@class='ng-option']"))
            )

            # Fetch all available service options
            options = driver.find_elements(By.XPATH, "//ng-dropdown-panel//div[@class='ng-option']")

            if not options:
                raise AssertionError("No services found in the dropdown.")

            # Pick and click a random service
            random_option = random.choice(options)
            service_name = random_option.text
            random_option.click()

            print(f"✅ Selected service: {service_name}")

        with allure.step('click on Save Button'):
            click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["Save Staff"])

            print(f"✅TC-011:Staff added successfully")

        # ✅ Count only after success
        used_names.add(staff["name"])

        # Break if target met
        if len(used_names) >= 2: # Change 3 to 50
            break

        # ✅ Reopen form only if more services are to be added
        time.sleep(5)
        with allure.step('Click New staff Button for next entry'):
            click_menu_option_and_wait(driver, By.XPATH, xpath.New_Staff)