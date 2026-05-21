# vehicle_form.py
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import FMS.shared_resources as shared_resources
import time
from config import xpaths

@allure.feature('Manage Fleets')
@allure.story('Add new vehicle')
def _addNewVehicle(setup_driver):
    driver = setup_driver
    time.sleep(2)
    wait = WebDriverWait(driver, 10)

    global reg_no
    with allure.step('Enter Reg. No.'):
        from FMS.Test.test_fms import generate_random_string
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

    with allure.step('Enter Fuel Type'):
        fuelType = Select(wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '#truckFormID > fieldset > div:nth-child(1) > div.col-lg-9 > div > div:nth-child(13) > div > select'))))
        fuelType.select_by_value('2')

    with allure.step('Select Type of Purchase'):
        typeOfPurchase = Select(wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ':nth-child(12) > .form-group > .form-control'))))
        typeOfPurchase.select_by_value('1')

    with allure.step('Select Type of Vehicle'):
        TypeofVehicle = Select(wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '#truckFormID > fieldset > div:nth-child(1) > div.col-lg-9 > div > div:nth-child(14) > div > select'))))
        TypeofVehicle.select_by_value('1711')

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