import allure
import time
from allure_commons.types import AttachmentType
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import Select
import pytest


# Setup WebDriver
@pytest.fixture(scope="module")
def setup_driver():
    driver_path = ChromeDriverManager().install()
    options = webdriver.ChromeOptions()
    service = Service(driver_path)
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.feature('Authentication')
@allure.story('Validate COB login page URL')
def test_loginPageUrl(setup_driver):
    driver = setup_driver
    wait = WebDriverWait(driver, 10)
    time.sleep(3)

    with allure.step('Open login page'):
        driver.get("https://admin.hypernymbiz.com/")
        wait.until(EC.visibility_of_element_located((By.TAG_NAME, "body")))

        allure.attach(driver.page_source, name="Login Page Source", attachment_type=AttachmentType.HTML)
        assert driver.current_url == "https://admin.hypernymbiz.com/"
    print("\n TC-001: Verified login page is accessible and validated URL")


@allure.feature('Authentication')
@allure.story('Verify elements on the login page')
def test_loginPageElements(setup_driver):
    driver = setup_driver
    wait = WebDriverWait(driver, 10)
    time.sleep(3)

    with allure.step('Check Email field exists'):
        assert wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'input[name="email"]')))

    with allure.step('Check Password field exists'):
        assert wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '#password')))

    with allure.step('Check Forgot Password exists'):
        assert wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '.pull-left')))

    with allure.step('Check Sign-in button exists'):
        assert wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'button[type="submit"]')))

    with allure.step('Check Remember me checkbox exists'):
        assert wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '.checkbox-custom')))
        
    print("TC-002: Verified All elements are visible on the login page")


@allure.feature('Authentication')
@allure.story('Verify Sign-in button is disabled with empty fields')
def test_disabledSigninButton(setup_driver):
    driver = setup_driver
    wait = WebDriverWait(driver, 10)
    time.sleep(3)

    with allure.step('Verify Sign-in button is disabled'):
        signinBtn = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'button[type="submit"]')))
        assert not signinBtn.is_enabled()
    
    print("TC-003: Verified Sign-in button is disabled with empty fields")


@allure.feature('Authentication')
@allure.story('Verify unsuccessful login with invalid email/password')
def test_unsuccessfulLogin(setup_driver):
    driver = setup_driver
    wait = WebDriverWait(driver, 10)

    invalidEmail = "invalid_email@example.com"
    invalidPassword = "incorrect_Password"
    
    with allure.step('Enter invalid email'):
        emailField = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'input[name="email"]')))
        emailField.clear()
        emailField.send_keys(invalidEmail)

    with allure.step('Enter invalid password'):
        passwordField = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '#password')))
        passwordField.clear()
        passwordField.send_keys(invalidPassword)

    with allure.step('Click Sign-in button and verify URL'):
        signinBtn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[type="submit"]')))
        assert signinBtn.is_enabled(), "Sign-in button should be enabled with input"
        signinBtn.click()

        time.sleep(3)

        current_url = driver.current_url
        allure.attach(current_url, name="Current URL", attachment_type=AttachmentType.TEXT)
        if current_url != "https://admin.hypernymbiz.com/":
            allure.attach(driver.page_source, name="Unsuccessful Login Test Failed", attachment_type=AttachmentType.HTML)
            allure.attach(driver.get_screenshot_as_png(), name="Unsuccessful Login Failed Screenshot", attachment_type=AttachmentType.PNG)
            assert current_url == "https://admin.hypernymbiz.com/", "Unsuccessful login test failed"

    print("TC-004: Verified unsuccessful login with invalid email/password")


@allure.feature('Authentication')
@allure.story('Verify Remember Me checkbox functionality')
def test_rememberMeCheckbox(setup_driver):
    driver = setup_driver
    wait = WebDriverWait(driver, 10)
    
    invalid_email = "email123@example.com"
    password = "temp@Password"

    with allure.step('Enter invalid email'):
        email_field = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[name="email"]')))
        email_field.clear()
        email_field.send_keys(invalid_email)

    with allure.step('Enter valid password'):
        password_field = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '#password')))
        password_field.clear()
        password_field.send_keys(password)

    with allure.step('Verify checkbox is not selected initially'):
        checkbox = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".checkbox-custom")))
        assert not checkbox.is_selected()

    with allure.step('Select Remember Me checkbox'):
        checkbox.click()
        time.sleep(2)

    with allure.step('Deselect Remember Me checkbox'):
        checkbox.click()
        assert not checkbox.is_selected()
        time.sleep(2)

    print("TC-005: Verified Remember Me checkbox functionality")


@allure.feature('Authentication')
@allure.story('Successful login')
def test_successfulLogin(setup_driver):
    driver = setup_driver
    wait = WebDriverWait(driver, 10)

    with allure.step('Enter email'):
        emailInput = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[name="email"]')))
        emailInput.clear()
        emailInput.send_keys("support@hypernymbiz.com")

    with allure.step('Enter password'):
        passwordInput = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '#password')))
        passwordInput.clear()
        passwordInput.send_keys("Prod@Support1")

    with allure.step('Click login button'):
        btnLogin = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[type="submit"]')))
        btnLogin.click()
        time.sleep(3)

    with allure.step('Wait for login to complete'):
        wait.until(EC.url_to_be("https://admin.hypernymbiz.com/admin/dashboard"))

    with allure.step('Verify login'):
        current_url = driver.current_url
        allure.attach(current_url, name="Current URL", attachment_type=AttachmentType.TEXT)

        if current_url != "https://admin.hypernymbiz.com/admin/dashboard":
            allure.attach(driver.page_source, name="Failed Login Page Source", attachment_type=AttachmentType.HTML)
            allure.attach(driver.get_screenshot_as_png(), name="Failed Login Screenshot", attachment_type=AttachmentType.PNG)
        
        assert current_url == "https://admin.hypernymbiz.com/admin/dashboard", "Login failed"
    
    print("TC-006: Verified successful Login")


@allure.feature('Authentication')
@allure.story('Logout Account')
def test_logout(setup_driver):
    driver = setup_driver
    wait = WebDriverWait(driver, 10)
    time.sleep(2)

    with allure.step('Click on user avatar to open logout menu'):
        avatar = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.avatar')))
        avatar.click()
        time.sleep(2)

    with allure.step('Click logout button'):
        logout = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.dropdown-menu :nth-child(2)')))
        logout.click()
        time.sleep(3)

    with allure.step('Verify logout'):
        wait.until(EC.url_to_be("https://admin.hypernymbiz.com/"))
        current_url = driver.current_url
        allure.attach(current_url, name="Current URL", attachment_type=AttachmentType.TEXT)

        if current_url != "https://admin.hypernymbiz.com/":
            allure.attach(driver.page_source, name="Logout Failed", attachment_type=AttachmentType.HTML)
            allure.attach(driver.get_screenshot_as_png(), name="Failed Logout Screenshot", attachment_type=AttachmentType.PNG)
            assert current_url == "https://admin.hypernymbiz.com/", "Logout Failed"

    print("TC-007: Verified successful Logout")