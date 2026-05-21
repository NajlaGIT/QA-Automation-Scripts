import time
import random
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from Syncro.config import xpath
from Syncro.config.css_selectors import CSS_SELECTORS
from Syncro.config.hospital_services import hospital_services

@allure.feature('Add Service')
@allure.story('Verify adding new services')
def _addnewservice(setup_driver):
    driver = setup_driver
    used_names = set()

    # Open the form ONCE before the loop
    with allure.step('Initial click on New Services Button'):
        from Syncro.Test.test_syncro import click_menu_option_and_wait
        time.sleep(5)
        click_menu_option_and_wait(driver, By.XPATH, xpath.New_Service)
        print("✅ TC-003:Services Form appeared successfully")

    for service in hospital_services:
        if service["name"] in used_names:
            continue

        used_names.add(service["name"])
        # with allure.step('click New Services Button'):
        #     click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["New Service"])
        #     print("✅ TC-003:Services Form appeared successfully")
        with allure.step('enter service name'):
            Name = click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["Service Name"])
            Name.send_keys(service["name"])

        with allure.step('select Category'):
            Category = click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["Category dropdown"])
            Category.click()

            # Wait for the dropdown panel to load
            WebDriverWait(driver, 5).until(
                EC.presence_of_all_elements_located((By.XPATH, "//ng-dropdown-panel//div[@class='ng-option']")))

            # Grab all category options
            options = driver.find_elements(By.XPATH, "//ng-dropdown-panel//div[@class='ng-option']")

            if not options:
                raise AssertionError("No categories found in the dropdown.")

            # Pick a random one
            random_option = random.choice(options)
            category_name = random_option.text
            random_option.click()

            print(f"✅ Selected category: {category_name}")

        with allure.step('select Duration'):
            Duration = click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["Duration dropdown"])
            Duration.click()

            # Wait for dropdown panel to appear and options to load
            WebDriverWait(driver, 5).until(
                EC.presence_of_all_elements_located((By.XPATH, "//ng-dropdown-panel//div[@class='ng-option']")))

            # Find all visible options
            options = driver.find_elements(By.XPATH, "//ng-dropdown-panel//div[@class='ng-option']")

            if not options:
                raise AssertionError("No options found in dropdown.")

            # Select a random one
            selected_option = random.choice(options)
            selected_option_text = selected_option.text
            selected_option.click()

            print(f"✅ Selected dropdown option: {selected_option_text}")

        with allure.step('Enter Price'):
            Price = click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["Price"])
            Price.send_keys(str(random.randint(500, 5000)))

        with allure.step('Add Description'):
            description = click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["Description"])
            description.send_keys(service["description"])

        with allure.step('click on Save Button'):
            click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["Save Button"])

            print(f"✅TC-004:Service added successfully")

        # Count only after success
        used_names.add(service["name"])

        # Break if target met
        if len(used_names) >= 1: # Change 3 to 50
            break

        # Reopen form only if more services are to be added
        time.sleep(5)
        with allure.step('Click New Services Button for next entry'):
            click_menu_option_and_wait(driver, By.XPATH, xpath.New_Service)

