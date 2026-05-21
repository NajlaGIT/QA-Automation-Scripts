import time
import allure
import string
import random
from seleniumProject.Scripts.data_packet_script import start_data_packet_thread
import seleniumProject.shared_resources as shared_resources
from allure_commons.types import AttachmentType
from selenium import webdriver
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from chromedriver_autoinstaller import install as install_chromedriver
from selenium.webdriver.chrome.service import Service as ChromeService

from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import Select
import pytest

# Global Variables
reg_no = None

# Function to generate random string
def generate_random_string(length):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

# Function to generate a random 8-digit number
def generate_random_number():
    return ''.join(str(random.randint(0, 9)) for _ in range(10))

# Setup WebDriver
# @pytest.fixture(scope="module")
# def setup_driver():
#     driver_path = ChromeDriverManager().install()
#     options = webdriver.ChromeOptions()
#     service = Service(driver_path)
#     driver = webdriver.Chrome(service=service, options=options)
#     driver.maximize_window()
#     yield driver
#     driver.quit()


@pytest.fixture(scope = "module")
def setup_driver():
    # Install ChromeDriver using chromedriver-autoinstaller
    chromedriver_path = install_chromedriver()
    service = ChromeService(executable_path=chromedriver_path)
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.feature('Authentication')
@allure.story('Validate login page URL')
def test_loginPage(setup_driver):
    driver = setup_driver
    with allure.step('Open login page'):
        driver.get("https://fms-staging.hypernymbiz.com/")
        allure.attach(driver.page_source, name="Login Page Source", attachment_type=AttachmentType.HTML)
        assert driver.current_url == "https://fms-staging.hypernymbiz.com/"
    print("TC-001: Verify login page is accessible and validate URL")

@allure.feature('MFA Verification')
@allure.story('Validate the MFA')
def test_MFA(setup_driver):
    driver = setup_driver
    with (allure.step('Skip the MFA')):
        try:
            assert WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Skip']"))).click()
            print("Skipped MFA")
        except:
            pass


@allure.feature('Authentication')
@allure.story('Verify elements on the login page')
def test_verify_login_page_elements(setup_driver):
    driver = setup_driver
    time.sleep(2)
    with allure.step('Check Email field exists'):
        assert driver.find_element(By.CSS_SELECTOR, 'input[formcontrolname="email"]')
    with allure.step('Check Password field exists'):
        assert driver.find_element(By.CSS_SELECTOR, 'input[formcontrolname="password"]')
    with allure.step('Check Forgot Password exists'):
        assert driver.find_element(By.CSS_SELECTOR, ".clearfix > .btn")
    with allure.step('Check Sign-in button exists'):
        assert driver.find_element(By.CSS_SELECTOR, 'button.btn.btn-round1[type="submit"]')
    with allure.step('Check Remember me checkbox exists'):
        assert driver.find_element(By.CSS_SELECTOR, ".checkbox-custom")
    print("TC-002: All elements on the login page verified successfully")


@allure.feature('Authentication')
@allure.story('Verify Sign-in button is disabled with empty fields')
def test_sign_in_button_disabled_empty_fields(setup_driver):
    driver = setup_driver
    with allure.step('Verify Sign-in button is disabled'):
        sign_in_button = driver.find_element(By.CSS_SELECTOR, "form.ng-untouched > .btn-primary")
        assert not sign_in_button.is_enabled()
    print("TC-003: Sign-in button disabled with empty fields")


@allure.feature('Authentication')
@allure.story('Verify unsuccessful login with invalid email')
def test_unsuccessful_login_invalid_email(setup_driver):
    driver = setup_driver
    invalid_email = "invalid_email@example.com"
    password = "incorrect_Password"
    with allure.step('Enter invalid email'):
        email_field = driver.find_element(By.CSS_SELECTOR, 'input[formcontrolname="email"]')
        email_field.clear()
        email_field.send_keys(invalid_email)
    with allure.step('Enter valid password'):
        password_field = driver.find_element(By.CSS_SELECTOR, 'input[formcontrolname="password"]')
        password_field.clear()
        password_field.send_keys(password)
    with allure.step('Click Sign-in button and verify error'):
        sign_in_button = driver.find_element(By.CSS_SELECTOR, 'button.btn.btn-round1[type="submit"]')
        assert sign_in_button.is_enabled()
        sign_in_button.click()
        time.sleep(2)
        error_message = driver.find_element(By.CSS_SELECTOR, "#swal2-html-container").text
        allure.attach(error_message, name="Error Message", attachment_type=AttachmentType.TEXT)
        assert "Invalid email/password" in error_message, f"Expected error message 'Invalid email/password', but got: {error_message}"
        confirm_message = driver.find_element(By.CSS_SELECTOR, ".swal2-confirm")
        confirm_message.click()
    print("TC-004: Unsuccessful login with invalid email verified")


@allure.feature('Authentication')
@allure.story('Verify Remember Me checkbox functionality')
def test_remember_me_checkbox(setup_driver):
    driver = setup_driver
    invalid_email = "email123@example.com"
    password = "temp@Password"
    with allure.step('Enter invalid email'):
        email_field = driver.find_element(By.CSS_SELECTOR, 'input[formcontrolname="email"]')
        email_field.clear()
        email_field.send_keys(invalid_email)
    with allure.step('Enter valid password'):
        password_field = driver.find_element(By.CSS_SELECTOR, 'input[formcontrolname="password"]')
        password_field.clear()
        password_field.send_keys(password)
    with allure.step('Verify checkbox is not selected initially'):
        checkbox = driver.find_element(By.CSS_SELECTOR, ".checkbox-custom")
        assert not checkbox.is_selected()
    with allure.step('Select Remember Me checkbox'):
        checkbox.click()
        time.sleep(3)
    with allure.step('Deselect Remember Me checkbox'):
        checkbox.click()
        time.sleep(3)
        assert not checkbox.is_selected()
    print("TC-005: Remember Me checkbox functionality verified")


@allure.feature('Authentication')
@allure.story('Successful login')
def test_loginSuccessful(setup_driver):
    driver = setup_driver
    wait = WebDriverWait(driver, 10)
    with allure.step('Enter email'):
        email = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[formcontrolname="email"]')))
        email.clear()
        email.send_keys("hntestfmsri0705@yopmail.com")

    with allure.step('Enter password'):
        password = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[formcontrolname="password"]')))
        password.clear()
        password.send_keys("Aa12345678@")

    with allure.step('Click login button'):
        btnLogin = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'button.btn.btn-round1[type="submit"]')))
        btnLogin.click()

    @allure.feature('MFA Verification')
    @allure.story('Validate the MFA')
    def test_MFA(setup_driver):
        driver = setup_driver
        with (allure.step('Skip the MFA')):
            try:
                assert WebDriverWait(driver, 15).until(
                    EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Skip']"))).click()
                print("Skipped MFA")
            except:
                pass

    with allure.step('Wait for login to complete'):
        time.sleep(10)

    with allure.step('Verify login'):
        current_url = driver.current_url
        allure.attach(current_url, name="Current URL", attachment_type=AttachmentType.TEXT)
        if current_url != "https://fms-staging.hypernymbiz.com/iol/iol-dashboard":
            allure.attach(driver.page_source, name="Failed Login Page Source", attachment_type=AttachmentType.HTML)
            allure.attach(driver.get_screenshot_as_png(), name="Failed Login Screenshot", attachment_type=AttachmentType.PNG)
            assert current_url == "https://fms-staging.hypernymbiz.com/iol/iol-dashboard", "Login failed"
    
    with allure.step('Skip First time reset password if shown'):
        try:
            skip_for_now = wait.until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Skip for Now']")))
            # Click the "Skip for Now" button
            ActionChains(driver).move_to_element(skip_for_now).click().perform()
            time.sleep(2)
            print("Skip for Now button clicked")
        except Exception as e:
            # If "Skip for Now" is not found, proceed to the next test case
            print("Skip for Now button not found. Proceeding to the next test case")

    print("TC-007: Login successful")


@allure.feature('Manage Fleets')
@allure.story('Add new vehicle')
def test_addNewVehicle(setup_driver):
    driver = setup_driver
    time.sleep(2)
    wait = WebDriverWait(driver, 10)
    with allure.step('Expand Fleets'):
        fleetsModule = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ':nth-child(3) > .mat-list-item > .mat-list-item-content')))
        fleetsModule.click()
        time.sleep(2)

    with allure.step('Open Manage Fleets'):
        fleetsModule = wait.until(EC.visibility_of_element_located((By.XPATH, "//span[text()='Manage Fleets']")))
        fleetsModule.click()
        time.sleep(2)

    with allure.step('Click Filters'):
        Filters = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.ri-filter-2-fill')))
        Filters.click()
        time.sleep(2)

    with allure.step('Open Add New Vehicle Form'):
        addNewVehicle = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.col-lg-12 > .btn')))
        addNewVehicle.click()
        time.sleep(2)

    global reg_no
    with allure.step('Enter Reg. No.'):
        reg_no = f'FR-{generate_random_string(4)}'
        regNoField = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.col-lg-9 > .row > :nth-child(1) > .form-group > .input-icon > .form-control')))
        regNoField.send_keys(reg_no)

    with allure.step('Enter Engine No.'):
        engineNo = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.col-lg-9 > .row > :nth-child(2) > .form-group > .input-icon > .form-control')))
        engineNo.send_keys(generate_random_string(8))

    with allure.step('Enter Chassis No.'):
        chassisNo = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ':nth-child(3) > .form-group > .input-icon > .form-control')))
        chassisNo.send_keys(generate_random_string(8))

    with allure.step('Enter Vehicle Make'):
        make = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ':nth-child(4) > .form-group > .input-icon > .form-control')))
        make.send_keys('2012')

    with allure.step('Enter Model'):
        model = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ':nth-child(5) > .form-group > .input-icon > .form-control')))
        model.send_keys('2012')

    with allure.step('Enter Year of Manufacturing'):
        manufacturing = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ':nth-child(6) > .form-group > .input-icon > .form-control')))
        manufacturing.send_keys('2014')

    with allure.step('Enter Color'):
        color = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ':nth-child(7) > .form-group > .input-icon > .form-control')))
        color.send_keys('Blue')

    with allure.step('Enter Odometer'):
        odometer = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ':nth-child(8) > .form-group > .form-control')))
        odometer.send_keys('280')

    with allure.step('Enter Engine Capicity'):
        engineCapacity = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ':nth-child(9) > .form-group > .form-control')))
        engineCapacity.send_keys('4000')

    with allure.step('Enter No. of Wheels'):
        wheels = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ':nth-child(10) > .form-group > .form-control')))
        wheels.send_keys('8')

    with allure.step('Enter Fuel Tank Capacity'):
        fuelTank = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ':nth-child(11) > .form-group > .form-control')))
        fuelTank.send_keys('60')

    with allure.step('Select Type of Purchase'):
        typeOfPurchase = Select(wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ':nth-child(12) > .form-group > .form-control'))))
        typeOfPurchase.select_by_value('1')

    with allure.step('Select Type of Vehicle'):
        typeOfVehicle = Select(wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ':nth-child(13) > .form-group > .form-control'))))
        typeOfVehicle.select_by_visible_text('default')

    # global selectedDeviceID
    with allure.step('Select Device'):
        trackingDevice = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[formcontrolname="device"]')))
        trackingDevice.click()
        trackingDeviceId = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.ui-dropdown-item')))
        shared_resources.selectedDeviceID = int(trackingDeviceId.text)
        trackingDeviceId.click()
    print(f"Selected value: {shared_resources.selectedDeviceID}")

    with allure.step('Select date Commissioned'):
        wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[formcontrolname="date_commissioned"]'))).click()
        dateOfCommissioned = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.ui-datepicker-today > .ui-state-default')))
        dateOfCommissioned.click()

    with allure.step('Select Speed Limit Checkbox'):
        speedLimitCheckbox = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'label[for="checkbox1"]')))
        driver.execute_script("arguments[0].click();", speedLimitCheckbox)

    with allure.step('Enter Speed Threshold'):
        speedLimitField = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[formcontrolname="speed_threshold"]')))
        speedLimitField.send_keys('35')

    with allure.step('Select Harsh Acceleration Checkbox'):
        harshAccelerationCheckbox = driver.find_element(By.CSS_SELECTOR, '[id="checkbox2"]')
        driver.execute_script("arguments[0].click();", harshAccelerationCheckbox)

    with allure.step('Select Harsh Braking Checkbox'):
        harshBrakingCheckbox = driver.find_element(By.CSS_SELECTOR, '[id="checkbox3"]')
        harshBrakingCheckbox.click()

    with allure.step('Select Geozone Checkbox'):
        geozoneCheckbox = driver.find_element(By.CSS_SELECTOR, '[id="checkbox4"]')
        geozoneCheckbox.click()

    with allure.step('Select Sharp Turning Checkbox'):
        sharpTurningCheckbox = driver.find_element(By.CSS_SELECTOR, '[id="checkbox5"]')
        sharpTurningCheckbox.click()

    with allure.step('Click Save'):
        saveBtn = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '#editpop1 > .modal-dialog > .modal-content > .modal-footer > .btn-success')))
        saveBtn.click()
        time.sleep(1)

    with allure.step('Confirm Succcess Popup'):
        successOkBtn = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.swal2-confirm')))
        successOkBtn.click()
        time.sleep(1)
    print("TC-008: Verify succesfully adding new vehicle")


@allure.feature('Manage Fleets')
@allure.story('Create & assign Fleet to vehicle')
def test_addFleet(setup_driver):
    driver = setup_driver
    time.sleep(4)
    with allure.step('Open Fleets Tab'):
        fleetsTab = driver.find_element(By.CSS_SELECTOR, 'div.mat-tab-labels > div[aria-posinset="3"]')
        fleetsTab.click()
        time.sleep(2)

    with allure.step('Click on Filters'):
        fleetFilters = driver.find_element(By.CSS_SELECTOR, '.ri-filter-2-fill')
        fleetFilters.click()
        time.sleep(2)

    with allure.step('Open Add New Fleet Form'):
        addNewFleet = driver.find_element(By.CSS_SELECTOR, '.col-lg-12 > .btn')
        addNewFleet.click()
        time.sleep(2)

    with allure.step('Enter Fleet Name'):
        fleetNameField = driver.find_element(By.CSS_SELECTOR, '#fleetFormID input[formcontrolname="name"]')
        fleetNameField.send_keys('AutoTestFleet')
        time.sleep(2)

    global reg_no
    with allure.step('Select Vehicle'):
        fleetVehicleDropdown = driver.find_element(By.CSS_SELECTOR, '#fleetFormID .ui-multiselect-label-container')
        fleetVehicleDropdown.click()
        searchVehicle = driver.find_element(By.CSS_SELECTOR, '#fleetFormID [placeholder="Search"]')
        searchVehicle.send_keys(reg_no)
        selectVehicle = driver.find_element(By.CSS_SELECTOR, 'div[role="checkbox"]').click()
        driver.find_element(By.CSS_SELECTOR, '#fleetFormID .ng-star-inserted a[tabindex="0"]').click()
        saveFleet = driver.find_element(By.CSS_SELECTOR, '.modal-footer button[form="fleetFormID"]')
        saveFleet.click()
        time.sleep(3)

    with allure.step('Confirm Success Popup'):
        successOkBtn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.swal2-confirm')))
        successOkBtn.click()
        time.sleep(1)
    print("TC-011: Verify Create and Assign Fleet to Vehicle")


@allure.feature('Manage Fleets')
@allure.story('Verify Updating Vehicle details')
def test_updateVehicle(setup_driver):
    driver = setup_driver
    time.sleep(4)
    with allure.step('Open Vehicles listing tab'):
        vehicleListingTab = driver.find_element(By.CSS_SELECTOR, 'div.mat-tab-labels > div[aria-posinset="1"]')
        vehicleListingTab.click()
        time.sleep(2)

    with allure.step('Click Edit Vehicle Button'):
        editVehicleBtn = driver.find_element(By.CSS_SELECTOR, 'tbody tr:first-child td button[ptooltip="Edit"]')
        editVehicleBtn.click()
        time.sleep(2)

    with allure.step('Change Engine No.'):
        engineNoField = driver.find_element(By.CSS_SELECTOR, '.col-lg-9 > .row > :nth-child(2) > .form-group > .input-icon > .form-control')
        engineNoField.clear()
        engineNoField.send_keys(generate_random_string(8))
        time.sleep(2)

    with allure.step('Change Chassis No.'):
        chassisNoField = driver.find_element(By.CSS_SELECTOR, ':nth-child(3) > .form-group > .input-icon > .form-control')
        chassisNoField.clear()
        chassisNoField.send_keys(generate_random_string(8))
        time.sleep(2)

    with allure.step('Chaneg Vehicle Make'):
        makeField = driver.find_element(By.CSS_SELECTOR, ':nth-child(4) > .form-group > .input-icon > .form-control')
        makeField.clear()
        makeField.send_keys('2000')
        time.sleep(2)

    with allure.step('Change Model'):
        modelField = driver.find_element(By.CSS_SELECTOR, ':nth-child(5) > .form-group > .input-icon > .form-control')
        modelField.clear()
        modelField.send_keys('2000')
        time.sleep(2)

    with allure.step('Change Year of Manufacturing'):
        manufacturingField = driver.find_element(By.CSS_SELECTOR, ':nth-child(6) > .form-group > .input-icon > .form-control')
        manufacturingField.clear()
        manufacturingField.send_keys('2022')
        time.sleep(2)

    with allure.step('Change Color'):
        colorField = driver.find_element(By.CSS_SELECTOR, ':nth-child(7) > .form-group > .input-icon > .form-control')
        colorField.clear()
        colorField.send_keys('Red')
        time.sleep(2)

    with allure.step('Click Update Button'):
        updateVehicleBtn = driver.find_element(By.CSS_SELECTOR, '#editpop1 > .modal-dialog > .modal-content > .modal-footer > .btn-success')
        updateVehicleBtn.click()
        time.sleep(3)

    with allure.step('Confirm Success Popup'):
        confirmBtn = driver.find_element(By.CSS_SELECTOR, '.swal2-confirm')
        confirmBtn.click()
        time.sleep(1)
    print("TC-008: Verify successfully updating Vehicle details")


@allure.feature('Manage Drivers')
@allure.story('Verify driver creation')
def test_driverCreation(setup_driver):
    driver = setup_driver
    # Initialize WebDriverWait
    wait = WebDriverWait(driver, 10)

    time.sleep(2)
    with allure.step('Expand Drivers Menu'):
        driversMenu = driver.find_element(By.CSS_SELECTOR, '#drivers')
        driversMenu.click()
        time.sleep(2)

    with allure.step('Open Manage Drivers Page'):
        manageDrivers = driver.find_element(By.CSS_SELECTOR, '#manage-drivers')
        manageDrivers.click()
        time.sleep(2)

    with allure.step('Click Filters'):
        manageDriverFilters = driver.find_element(By.CSS_SELECTOR, 'div.container-fluid.full-open-sidebar.page-content > div > div > div > div > a > i')
        manageDriverFilters.click()
        time.sleep(2)

    with allure.step('Open Add Driver Form'):
        addNewDriver = driver.find_element(By.CSS_SELECTOR, 'button.btn.btn-lg.btn-block.btncolor.fs-14 i.ri-add-circle-fill + span')
        addNewDriver.click()
        time.sleep(2)

    # Generate a unique contact number
    base_contact_number = generate_random_number()

    with allure.step('Enter Driver Name'):
        Name = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[formcontrolname="name"]')))
        Name.send_keys('Ali Khan')

    with allure.step('Enter Employee Id'):
        EmployeeID = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[id="eid"]')))
        EmployeeID.send_keys(base_contact_number)  # Keeps Employee ID numeric and unique

    with allure.step('Select Date of Birth'):
        BirthDate = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[name="dateOfBirth"]')))
        BirthDate.click()
        SelectBirthDate = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/ngb-modal-window/div/div/app-driver-form/div[2]/form/div[1]/div/div[3]/div/p-calendar/span/div/div/div[2]/table/tbody/tr[2]/td[3]/a")))
        SelectBirthDate.click()

    with allure.step('Select Date of Joining'):
        JoinedDate = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[name="joiningDate"]')))
        JoinedDate.click()
        SelectJoinedDate = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'p-calendar span .ui-datepicker-calendar a.ui-state-highlight')))
        SelectJoinedDate.click()

    with allure.step('Enter Salary'):
        Salary = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[formcontrolname="salary"]')))
        Salary.send_keys("50000")

    with allure.step('Enter Marital status'):
        MaritalStatus = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[formcontrolname="marital_status"]')))
        MaritalStatus.click()
        SelectMaritalStatus = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[formcontrolname="marital_status"] > option[value="1"]')))
        SelectMaritalStatus.click()

    with allure.step('Enter Gender'):
        Gender = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[formcontrolname="gender"]')))
        Gender.click()
        SelectGender = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'select[formcontrolname="gender"] > option[value="1"]')))
        SelectGender.click()

    with allure.step('Enter Contact Number'):
        ContactNumber = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[type="text"][placeholder="999999999"]')))
        ContactNumber.clear()
        driver.execute_script("arguments[0].value = arguments[1];", ContactNumber, base_contact_number)
        ContactNumber.click() 

    with allure.step('Enter Driver email'):
        emailwithID = f"driver{base_contact_number}@yopmail.com"
        Email = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[id="email"]')))
        Email.send_keys(emailwithID)

    with allure.step('Enter Driver Account Password'):
        Password = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[id="password"][placeholder="Enter password"][type="password"]')))
        Password.send_keys("Aa123456@")

    with allure.step('POI Checkbox'):
        POI = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[id="poi"]')))
        POI.click()

    time.sleep(2)

    with allure.step('Save Driver Details'):
        try:
            saveDriverButton = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[form="driverFormID"]')))
            saveDriverButton.click()
            time.sleep(2)
            succesfullOK = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[class="swal2-confirm swal2-styled"]')))
            succesfullOK.click()
            print(f"Driver form for {emailwithID} submitted successfully.")
        except Exception as e:
            print(f"Failed to submit the Driver form for {emailwithID}: {e}")
            driver.save_screenshot("submit_error.png")
            raise

    print("TC-011: Verify addition of a new driver")


@allure.feature('Manage Drivers')
@allure.story('Verify driver to Vehicle Allocation')
def test_driverToVehicleAllocation(setup_driver):
    driver = setup_driver
    # Initialize WebDriverWait
    wait = WebDriverWait(driver, 10)

    time.sleep(2)
    with allure.step('Open Driver to Vehicle Allocation Page'):
        driverVehicleAllocationMenu = driver.find_element(By.CSS_SELECTOR, '#driver-to-vehicle-allocation')
        driverVehicleAllocationMenu.click()
        time.sleep(2)

    with allure.step('Click Filters'):
        driverVehicleAllocationFilters = driver.find_element(By.CSS_SELECTOR, 'i.ri-filter-2-fill')
        driverVehicleAllocationFilters.click()
        time.sleep(2)

    with allure.step('Open Add Allocation Form'):
        addNewDriver = driver.find_element(By.CSS_SELECTOR, 'div[class="col-lg-12 pt-8 pb-8 ng-star-inserted"] button[type="button"][class="btn btn-lg btn-primary btn-block btncolor fs-14"]')
        addNewDriver.click()
        time.sleep(2)

    with allure.step('Select Vehicle from Dropdown'):
        vehicle_dropdown = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'p-dropdown[placeholder="Select vehicle"]')))
        vehicle_dropdown.click()
        selectVehicle = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'p-dropdownitem li.ui-dropdown-item')))
        selectVehicle.click()

    with allure.step('Select Driver from Dropdown'):
        driverDropdown = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'p-multiselect[placeholder="Select driver"]')))
        driverDropdown.click()
        time.sleep(2)
        selectDriver = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.ui-multiselect-items > p-multiselectitem:first-child > li > div > div.ui-chkbox-box')))
        selectDriver.click()
        closeDropdown = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'a.ui-multiselect-close')))
        closeDropdown.click()

    with allure.step('Select Start Date'):
        startDate = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'p-calendar[formcontrolname="start_date"]')))
        startDate.click()
        select_startdate = wait.until(EC.element_to_be_clickable((By.XPATH, "//tbody//tr//td//a[text()='1']")))
        select_startdate.click()
        time.sleep(2)


    with allure.step('Select End Date'):
        end_date_element = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'p-calendar[formcontrolname="end_date"]')))
        end_date_element.click() 
        select_end_date = wait.until(EC.element_to_be_clickable((By.XPATH, "//table/tbody/tr/td/a[text()='28']")))
        select_end_date.click()
        time.sleep(2)

    with allure.step('Save Driver to Vehicle Allocation form'):
        try:
            SaveButton = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[class="btn btn-success btn-round btn-block1"]')))
            SaveButton.click()
            succesfullOK = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[class="swal2-confirm swal2-styled"]')))
            succesfullOK.click()
            print(f"Allocation added successfully.")
        except Exception as e:
            print(f"Failed to submit the driver to vehicle allocation: {e}")
            driver.save_screenshot("submit_error.png")
            raise

    print("TC-011: Verify Successful Driver to Vehicle Allocation")


@allure.feature('Route & Dispatch')
@allure.story('Verify successful Route Creation')
def test_routeCreation(setup_driver):
    driver = setup_driver
    wait = WebDriverWait(driver, 10)
    time.sleep(2)

    with allure.step('Expand Route & Dispatch menu'):
        routeAndDispatchModule = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ':nth-child(4) > .mat-list-item > .mat-list-item-content')))
        routeAndDispatchModule.click()
        time.sleep(2)

    with allure.step('Open Route Services Page'):
        routeServicesMenu = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '#route-service')))
        routeServicesMenu.click()
        time.sleep(2)

    with allure.step('Click Filters'):
        routeServicesFilter = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'i.ri-filter-2-fill')))
        routeServicesFilter.click()
        time.sleep(2)

    with allure.step('Open Add Route Form'):
        addRouteBtn = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'div.popover-body > div > button[data-toggle="modal"]')))
        addRouteBtn.click()
        time.sleep(2)

    with allure.step('Enter Route Name'):
        routeName = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[formcontrolname="name"]')))
        routeName.send_keys("RouteABC")

    with allure.step('Select Traffic Awareness'):
        trafficAwarenessDropdown = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'select[formcontrolname="trafic_awareness"]')))
        trafficAwarenessDropdown.click()
        selectTrafficAwareness = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'option[value="TRAFFIC_AWARE"]')))
        selectTrafficAwareness.click()

    with allure.step('Search & select Origin'):
        orignField = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[formcontrolname="origin"]')))
        orignField.send_keys("Islamabad, Pakistan")
        time.sleep(3)
        orignField.send_keys(Keys.ARROW_DOWN)
        orignField.send_keys(Keys.ENTER)

    with allure.step('Search & select Destination'):
        destinationField = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[formcontrolname="destinations"]')))
        destinationField.send_keys("Wah Cantt, Pakistan")
        time.sleep(3)
        destinationField.send_keys(Keys.ARROW_DOWN)
        destinationField.send_keys(Keys.ENTER)
        time.sleep(4)

    with allure.step('Click Calculate Route button'):
        calculateRoute = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'div[class="col-sm-2 mb-10 ng-star-inserted"] button.btn.btn-primary')))
        calculateRoute.click()
        time.sleep(4)

    with allure.step('Save Route Details'):
        try:
            saveRouteBtn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[form="routeFormID"]')))
            saveRouteBtn.click()
            confirmRouteMessage = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[class="swal2-confirm swal2-styled"]')))
            confirmRouteMessage.click()
            print("Route Created successfully")
        except Exception as e:
            print("Failed to save the Route details")
            driver.save_screenshot("submit_error.png")
            raise
    print("TC-009: Verify successful Route Creation")
    

@allure.feature('Route & Dispatch')
@allure.story('Verify successfully Dispatch Route to Vehicle')
def test_routeDispatch(setup_driver):
    driver = setup_driver
    wait = WebDriverWait(driver, 10)
    time.sleep(2)

    with allure.step('Open Route Dispatch Page'):
        dispatchMenu = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'a[class="mat-list-item mat-focus-indicator"][id="dispatch"]')))
        dispatchMenu.click()
        time.sleep(2)

    with allure.step('Select Vehicle from dropdown'):
        vehicleDropdown = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'p-dropdown[placeholder="Select Vehicle"]')))
        vehicleDropdown.click()
        selectVehicleDropdown = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'ul > p-dropdownitem > li')))
        selectVehicleDropdown.click()

    with allure.step('Click on Dispatch to open form'):
        dispatchBtn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-toggle="modal"][class="label label-success"]')))
        dispatchBtn.click()
        time.sleep(3)

    with allure.step('Select Route from dropdown'):
        routeDropdown = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'select[formcontrolname="route_id"]')))
        routeDropdown.click()
        selectRoute = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'option[class="ng-star-inserted"]')))
        selectRoute.click()
        time.sleep(2)

    with allure.step('Select date'):
        dateField = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[placeholder="MM/DD/YYYY HH:MM AM/PM"][type="text"]')))
        dateField.click()
        selectDate = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.flatpickr-calendar .flatpickr-day.today')))
        selectDate.click()
        time.sleep(4)

    with allure.step('Click Save to dispatch route'):
        try:
            saveDispatchRouteBtn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[form="routeFormID"]')))
            saveDispatchRouteBtn.click()
            confirmDispatch = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[class="swal2-confirm swal2-styled"]')))
            confirmDispatch.click()
            print(f"Route allocated to vehicle successfully")
        except Exception as e:
            print(f"Failed to allocate route")
            driver.save_screenshot("submit_error.png")
            raise

    print("TC-009: Verify successfully Dispatch Route to Vehicle")


@allure.feature('Realtime Tracking')
@allure.story('Verify realtime vehicle tracking')
def test_realtimeTracking(setup_driver):
    # global selectedDeviceID
    driver = setup_driver
    time.sleep(2)
    with allure.step('Expand Fleets Module'):
        fleetsModule = driver.find_element(By.CSS_SELECTOR, ':nth-child(3) > .mat-list-item > .mat-list-item-content')
        fleetsModule.click()
        time.sleep(2)

    with allure.step('Open Realtime Tracking Page'):
        rtPage = driver.find_element(By.XPATH, "//span[text()='Real Time Tracking']")
        rtPage.click()
        time.sleep(2)

    with allure.step('Run Simulation Script'):
        start_data_packet_thread()
        time.sleep(2)

    # with allure.step('Search Vehicle'):
    # with allure.step('Enable Track Vehicle Checkbox'):
    # with allure.step('Enable Automatic Zoom Checkbox'):
    # with allure.step('Check vehicle movement'):
    print("TC-009: Verify realtime tracking")


@allure.feature('Playback')
@allure.story('Search Vehicle Playback')
def test_playback(setup_driver):
    driver = setup_driver
    wait = WebDriverWait(driver, 10)
    time.sleep(4)
    with allure.step('Open Playback Page'):
        playbackPage = driver.find_element(By.XPATH, "//span[text()='Playback']")
        playbackPage.click()
        time.sleep(2)

    global reg_no
    with allure.step('Select Fleet from Dropdown'):
        fleetDropdown = driver.find_element(By.CSS_SELECTOR, 'p-dropdown[formcontrolname="fleet_id"]').click()
        selectFleet = driver.find_element(By.CSS_SELECTOR, 'p-dropdown li[aria-label="AutoTestFleet"]').click()

    with allure.step('Select Vehicle from Dropdown'):
        vehicleDropdown = driver.find_element(By.CSS_SELECTOR, 'p-dropdown[formcontrolname="vehicle_id"]').click()
        searchveh = driver.find_element(By.CSS_SELECTOR, 'div > input[placeholder="Search"]').send_keys(reg_no) # use golbal variable reg no.
        selectVeh = driver.find_element(By.CSS_SELECTOR, 'p-dropdownitem > li[role="option"]').click()

    with allure.step('Select Time Interval'):
        selectTimeIntervalCurrentDay = driver.find_element(By.CSS_SELECTOR, '[type ="radio"][value="today"]').click()

    with allure.step('Click Search Button'):
        searchBtn = driver.find_element(By.CSS_SELECTOR, 'div > button[type="submit"]').click()
        time.sleep(10)

    with allure.step('Confirm popup message if shown'):
        try:
            popupMessageBtn = driver.find_element(By.CSS_SELECTOR, '.swal2-confirm')
            popupMessageBtn.click()
            # ActionChains(driver).move_to_element(popupMessageBtn).click().perform()
            time.sleep(2)
            print("Popup Message Confirmed")
        except Exception as e:
            # If "popup" is not found, proceed to the next test case
            print("Popup message not found. Proceeding to the next test case")

    with allure.step('Click the Play button'):
        playBtn = driver.find_element(By.CSS_SELECTOR, 'button.ng-star-inserted')
        playBtn.click()
        time.sleep(12)

    print("TC-008: Verify successfully searching Vehicle playback")


@allure.feature('Manage Fleets')
@allure.story('Verify successfully deleting a Vehicle')
def test_deleteVehicle(setup_driver):
    driver = setup_driver
    time.sleep(4)

    with allure.step('Open Manage Fleets'):
        fleetsModule = driver.find_element(By.XPATH, "//span[text()='Manage Fleets']")
        fleetsModule.click()
        time.sleep(2)

    with allure.step('Click Delete Vehicle Button'):
        deleteVehicleBtn = driver.find_element(By.CSS_SELECTOR, 'tbody tr:first-child td button[data-original-title="Delete"]')
        deleteVehicleBtn.click()
        time.sleep(2)
    
    with allure.step('Confirm the Delete Action on Popup'):
        confirmDeleteVehicleBtn = driver.find_element(By.CSS_SELECTOR, '.swal2-actions .swal2-confirm')
        confirmDeleteVehicleBtn.click()
        time.sleep(3)

    with allure.step('Confirm Success Popup'):
        confirmSuccessBtn = driver.find_element(By.CSS_SELECTOR, '.swal2-confirm')
        confirmSuccessBtn.click()
        time.sleep(1)
    print("TC-008: Verify successfully deleting a Vehicle")


# Logout Account
@allure.feature('Authentication')
@allure.story('Logout Account')
def test_logout(setup_driver):
    driver = setup_driver
    with allure.step('Logout Account'):
        driver.find_element(By.CSS_SELECTOR, '.avatar').click()
        time.sleep(2)
        logout = driver.find_element(By.CSS_SELECTOR, '.dropdown-menu .dropdown-item.pointer')
        logout.click()
        time.sleep(5)

    with allure.step('Verify logout'):
        current_url = driver.current_url
        allure.attach(current_url, name="Current URL", attachment_type=AttachmentType.TEXT)
        if current_url != "https://fms-staging.hypernymbiz.com/":
            allure.attach(driver.page_source, name="Logout Failed", attachment_type=AttachmentType.HTML)
            allure.attach(driver.get_screenshot_as_png(), name="Failed Logout Screenshot", attachment_type=AttachmentType.PNG)
            assert current_url == "https://fms-staging.hypernymbiz.com/", "Logout Failed"
    print("TC-011: Logout Successful")


@allure.feature('Authentication')
@allure.story('Verify Forgot & Reset Password')
def test_forgotPassword(setup_driver):
    driver = setup_driver
    wait = WebDriverWait(driver, 10)
    time.sleep(2)

    with allure.step('Click on Forgot Password link'):
        forgotPasswordLink = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'button[data-target="#forgotPassword"]')))
        forgotPasswordLink.click()
        time.sleep(2)

    with allure.step('Enter Email'):
        forgotPasswordEmailField = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[formcontrolname="currentEmail"]')))
        forgotPasswordEmailField.send_keys("hntestfmsri0705@yopmail.com")
        time.sleep(2)

    with allure.step('Click on Submit Button'):
        submitEmailBtn = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '#forgotButton')))
        submitEmailBtn.click()
        time.sleep(5)

    with allure.step('Confirmation Message Popup'):
        confirmMessageBtn = driver.find_element(By.CSS_SELECTOR, '.swal2-confirm')
        confirmMessageBtn.click()
        time.sleep(2)

    with allure.step('Open Yopmail'):
        driver.execute_script("window.open('https://yopmail.com/');")
        driver.switch_to.window(driver.window_handles[1])
        time.sleep(5)  # Wait for the email to load
    
    with allure.step('Enter Email'):
        yopmailEmailField = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'input#login')))
        yopmailEmailField.send_keys("hntestfmsri0705@yopmail.com")
        time.sleep(2)

    with allure.step('Click Login button to access inbox'):
        yopmailLoginBtn = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'button.md[title="Check Inbox @yopmail.com"]')))
        yopmailLoginBtn.click()
        time.sleep(2)
    
    with allure.step('Return to verify OTP Screen'):
        driver.close()
        driver.switch_to.window(driver.window_handles[0])
    
    with allure.step('Return to Login'):
        backToLoginBtn = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'button.theme-color-back')))
        backToLoginBtn.click()

    print("TC-011: Verify Forgot Password functionality is working fine")
