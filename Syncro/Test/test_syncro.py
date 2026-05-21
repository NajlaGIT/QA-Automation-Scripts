import pytest
import time
import allure
import random
from selenium import webdriver
from allure_commons.types import AttachmentType
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from chromedriver_autoinstaller import install as install_chromedriver

from Syncro.config import xpath
from Syncro.form.Add_Service import _addnewservice
from Syncro.form.Add_Staff import _addnewstaff
from Syncro.config.css_selectors import CSS_SELECTORS
from Syncro.config.hospital_services import hospital_services

# selected_service = random.choice(hospital_services)

# @pytest.fixture(scope="module")
# def setup_driver():
#     chromedriver_path = install_chromedriver()
#     service = ChromeService(executable_path=chromedriver_path)
#     driver = webdriver.Chrome(service=service)
#     driver.get(xpath.URL)
#     driver.maximize_window()
#     yield driver
#     driver.quit()

def click_menu_option_and_wait(driver, by, locator, wait_time=5):
    try:
        option = WebDriverWait(driver, wait_time).until(EC.element_to_be_clickable((by, locator)))
        print(f"Attempting to click on element: {option.get_attribute('outerHTML')}")
        option.click()
        time.sleep(wait_time)  # Allow any animation to settle
        return option
    except Exception as e:
        print(f"Failed to click element with {by}: {locator}, Error: {e}")
        # driver.save_screenshot("screenshot.png")
        raise


@pytest.fixture(autouse=True)
def wait_before_each_test():
    time.sleep(5)  # wait before each test runs


@allure.feature('URL Page')
@allure.story('Open URL page')
def test_url(setup_driver):
    driver = setup_driver
    with allure.step('Open URL page'):
        driver.get(xpath.URL)
        time.sleep(5)
        allure.attach(driver.page_source, name="URL Page", attachment_type=AttachmentType.HTML)
    print("✅ TC-001:URL successfully hit on browser")


@allure.feature('login page')
@allure.story('Navigate to login page')
def test_Login(setup_driver):
    driver = setup_driver
    with allure.step('click on email input field'):
        email_id = click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["email_field"])
    with allure.step('Enter valid email address'):
        email_id.send_keys("Qatest@yopmail.com")
        print("✅ TC-002:Email entered successfully")
    with allure.step('click on password input field'):
        password = click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["password"])
    with allure.step('Enter Strong Password'):
        password.send_keys("Aa123456@")
        print("✅ TC-002: Password entered successfully")
    with allure.step('click on login Button'):
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["login_button"])
        print("✅ TC-003: Login successfully")
time.sleep(10)


@allure.feature('Navigation')
@allure.story('Navigate Between all pages')
def test_Navigation(setup_driver):
    driver = setup_driver
    with allure.step('click on Appoitment page'):
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["appointments"])
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["list_view"])
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["calender_view"])

    with allure.step('click on Services & Staff button'):
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["Services & Staff button"])

    with allure.step('click on subscription button'):
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["subscription"])

    with allure.step('click on earnings & Payouts buttons'):
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["earning&payouts"])

    with allure.step('click on settings button'):
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["settings"])

    print("✅ TC-002:Successfully navigated between all pages")


@allure.feature('Services Tab')
@allure.story('Access Services Tab')
def test_ServicesTab(setup_driver):
    driver = setup_driver
    with allure.step('click on Services & Staff button'):
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["Services & Staff button"])
    print("✅TC-003:Services Tab clicked successfully")

@allure.feature('Service On boarding')
@allure.story('Create New Service')
def test_trigger_add_service(setup_driver):
    _addnewservice(setup_driver)
    print("add service function called successfully")


@allure.feature('Update Service')
@allure.story('Verify Updating a service')
def test_updateService(setup_driver):
    driver = setup_driver
    time.sleep(5)
    with allure.step('click on edit icon'):
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["edit Service"])
        print("✅TC-005: Edit button accessed successfully")

    with allure.step('click on update button'):
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["update service button"])
        print("✅TC-006: service updated successfully")
        time.sleep(5)


@allure.feature('Deletion Service')
@allure.story('Verify Deleting a service')
def test_deleteService(setup_driver):
    driver = setup_driver
    time.sleep(5)
    with allure.step('click on delete icon'):
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["delete service button"])
        print("✅TC-007: Deleted button accessed successfully")

    with allure.step('deletion confirmation popup appear'):
        click_menu_option_and_wait(driver,By.CSS_SELECTOR, CSS_SELECTORS["delete record button"])
        print("✅TC-008: Service deleted successfully")
        time.sleep(5)

@allure.feature('Staff Tab')
@allure.story('Access Staff Tab')
def test_StaffTab(setup_driver):
    driver = setup_driver
    with allure.step('click on staff Button'):
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["staff button"])
    print("✅ TC-009:Staff Tab clicked successfully")

def test_trigger_add_staff(setup_driver):
    _addnewstaff(setup_driver)

@allure.feature('Update Staff')
@allure.story('Verify Updating a Staff')
def test_updateStaff(setup_driver):
    driver = setup_driver
    time.sleep(5)
    with allure.step('click on edit icon'):
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["edit staff"])
        print("✅TC-012: Staff edit form displayed successfully")

    with allure.step('click on update button'):
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["update service button"])
        print("✅TC-013: service updated successfully")
        time.sleep(5)


@allure.feature('Deletion Staff')
@allure.story('Verify Deleting a Staff')
def test_deleteStaff(setup_driver):
    driver = setup_driver
    time.sleep(5)
    with allure.step('click on delete icon'):
        click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["delete staff button"])
        print("✅TC-014: Confirmation popup appeared")

    with allure.step('deletion Confirmation popup'):
        click_menu_option_and_wait(driver,By.CSS_SELECTOR, CSS_SELECTORS["delete staff"])
        print("✅TC-015: Service deleted successfully")
        time.sleep(5)

