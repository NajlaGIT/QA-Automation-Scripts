import random
import string
import allure
import pytest
import time

from pycparser.c_ast import Break
from pytest_selenium import driver
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from chromedriver_autoinstaller import install as install_chromedriver
from config import xpaths
import FMS.shared_resources as shared_resources


from FMS.Scripts.data_packet_script import start_data_packet_thread
from FMS.config.css_selector import CSS_SELECTORS
from FMS.config import xpaths
from FMS.config.xpaths import loader_selectors
from FMS.form.Dispatch import assign_route
from FMS.form.Dispatch_Route_Planner import add_dispatch_route_planner
from FMS.form.Route_Creation import add_route
from FMS.form.Route_Planner_Creation import add_route_planner
from FMS.form.vehicle_form import _addNewVehicle  # Import the vehicle form module
from FMS.form.Driver_form import add_driver  # Import the Driver form module
from FMS.form.Vehicle_Allocation import add_allocation # Import the vehicle form module


# Global Variables
reg_no = None

# Function to generate random string
def generate_random_string(length):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

# Function to generate a random 8-digit number
def generate_random_number():
    return ''.join(str(random.randint(0, 9)) for _ in range(10))


@pytest.fixture(scope="session")
def setup_driver():
    # Install ChromeDriver using chromedriver-autoinstaller
    chromedriver_path = install_chromedriver()
    service = ChromeService(executable_path=chromedriver_path)
    driver = webdriver.Chrome(service=service)
    driver.get(xpaths.URL)  # Access URL correctly from the xpaths module
    driver.maximize_window()
    yield driver
    driver.quit()


def click_menu_option_and_wait(driver, by, locator, wait_time=15):
    try:
        option = WebDriverWait(driver, wait_time).until(EC.element_to_be_clickable((by, locator)))
        print(f"Attempting to click on element: {option.get_attribute('outerHTML')}")
        option.click()
        time.sleep(wait_time)
    except Exception as e:
        print(f"Failed to click element with {by}: {locator}, Error: {e}")
        raise


def verify_vehicle_on_map(driver, vehicle_id, timeout=25):
    wait = WebDriverWait(driver, timeout)
    try:
        # Locate vehicle marker by ID or attribute (ensure your application provides unique markers for each vehicle)
        vehicle_marker_xpath = f"//div[@data-vehicle-id='{vehicle_id}']"
        vehicle_marker = wait.until(EC.presence_of_element_located((By.XPATH, vehicle_marker_xpath)))
        print(f"Vehicle marker found for vehicle ID: {vehicle_id}")

        # Optionally, check if the marker's position is updating (simulate movement)
        initial_position = vehicle_marker.location
        time.sleep(5)  # Wait to see if it moves
        updated_position = vehicle_marker.location
        assert initial_position != updated_position, "Vehicle position is not updating on the map."

    except Exception as e:
        print(f"Failed to verify vehicle on map: {e}")
        raise

@pytest.fixture(scope="session", autouse=True)
@allure.feature('Authenticatio')
@allure.story('Verify Successful Login')
def test_login(setup_driver):
    driver = setup_driver
    wait = WebDriverWait(driver, 20)

    try:
        # Enter email
        with allure.step('Enter Email'):
            email = wait.until(EC.presence_of_element_located((By.XPATH, xpaths.EMAIL_XPATH)))
            email.send_keys("hntestms15529@yopmail.com")
            time.sleep(2)

        # Enter password
        with allure.step('Enter Password'):
            password = wait.until(EC.presence_of_element_located((By.XPATH, xpaths.PASSWORD_XPATH)))
            password.send_keys("Aa123456@")
            time.sleep(2)

        # View password
        with allure.step('Enable View option'):
            view_password_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, xpaths.VIEW_PASSWORD_CLASS)))
            ActionChains(driver).move_to_element(view_password_button).click().perform()
            time.sleep(2)

        # Click login button
        with allure.step('Click on login button'):
            sign_in = wait.until(EC.element_to_be_clickable((By.XPATH, xpaths.SIGN_IN_XPATH)))
            ActionChains(driver).move_to_element(sign_in).click().perform()
            time.sleep(10)

        # Skip MFA if present
        with allure.step('Skip MFA'):
            try:
                WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Skip']"))).click()
                print("Skipped MFA")
            except:
                pass

        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'site-menu')]")))

        # Wait for loaders
        for loader in loader_selectors:
            try:
                WebDriverWait(driver, 15).until(EC.invisibility_of_element_located((By.XPATH, xpaths.loader_selectors)))
            except:
                pass

        time.sleep(3)
        print("✅ Page loaded, Login Successful")

    except Exception as e:
        print(f"An error occurred: {e}")
        raise

    # Dashboard Navigation
    # click_menu_option_and_wait(driver, By.XPATH, xpaths.OVERALL_DASHBOARD_XPATH)
    # click_menu_option_and_wait(driver, By.XPATH, xpaths.FLEET_DASHBOARD_XPATH)
    # click_menu_option_and_wait(driver, By.XPATH, xpaths.DRIVER_DASHBOARD_XPATH)
    # click_menu_option_and_wait(driver, By.XPATH, xpaths.MAINTENANCE_DASHBOARD_XPATH)

    # Fleet module
    # click_menu_option_and_wait(driver, By.XPATH, xpaths.RTT_XPATH)
    # click_menu_option_and_wait(driver, By.XPATH, xpaths.PLAYBACK_XPATH)
    click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["fleet"])
    click_menu_option_and_wait(driver, By.XPATH, xpaths.MANAGE_FLEET_XPATH)
    click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["fleet_filter"])

@allure.feature('Vehicle addition')
@allure.story('verify successful vehicle onboarding')
def test_vehicleonboard(setup_driver):
    driver = setup_driver
    wait = WebDriverWait(driver, 20)

    vehicle_id = 1
    try:
        time.sleep(5)

        AddVehicleButton = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["addnewvehicleform"])))
        AddVehicleButton.click()
        time.sleep(5)

        _addNewVehicle(driver)  # Call the add_vehicle function
        vehicle_id += 1

    except:
        pass

@allure.feature('Realtime Tracking')
@allure.story('Verify realtime vehicle tracking')
def test_realtimeTracking(setup_driver):
    driver = setup_driver
    # global selectedDeviceID
    time.sleep(2)
    with allure.step('Expand Fleets Module'):
        fleetsModule = driver.find_element(By.CSS_SELECTOR,
                                           ':nth-child(3) > .mat-list-item > .mat-list-item-content')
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
    with ((allure.step('Select Fleet from Dropdown'))):
        fleetDropdown = driver.find_element(By.CSS_SELECTOR, 'p-dropdown[formcontrolname="fleet_id"]')
        fleetDropdown.click()
        selectFleet = driver.find_element(By.CSS_SELECTOR, 'p-dropdown li[aria-label="AutoTestFleet"]')
        selectFleet.click()

    with (((allure.step('Select Vehicle from Dropdown')))):
        vehicleDropdown = driver.find_element(By.CSS_SELECTOR,'p-dropdown[formcontrolname="vehicle_id"]')
        vehicleDropdown.click()
        searchveh = driver.find_element(By.CSS_SELECTOR, 'div > input[placeholder="Search"]')
        searchveh.send_keys(reg_no)  # use golbal variable reg no.
        selectVeh = driver.find_element(By.CSS_SELECTOR, 'p-dropdownitem > li[role="option"]')
        selectVeh.click()

    with (allure.step('Select Time Interval')):
        selectTimeIntervalCurrentDay = driver.find_element(By.CSS_SELECTOR,'[type ="radio"][value="today"]')
        selectTimeIntervalCurrentDay.click()

    with (allure.step('Click Search Button')):
        searchBtn = driver.find_element(By.CSS_SELECTOR, 'div > button[type="submit"]')
        searchBtn.click()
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



    # Drivers Module
    # click_menu_option_and_wait(driver, By.XPATH, xpaths.DRIVER_XPATH)
    # click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["driver_menu"])
    # click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["ManageDRIVERS_menu"])
    # click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["Driver_filter_button"])
    #
    #Driver Creation
    # driver_id = 1
    # for i in range(1):
    #     time.sleep(5)
    #
    #     AddDriverButton = wait.until(
    #         EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["add_driver_button"])))
    #     AddDriverButton.click()
    #     time.sleep(5)
    #
    #     add_driver(driver, wait, driver_id)  # Call the add_driver function
    #     driver_id += 1
    #
    # time.sleep(80)
    #
    # # Driver to Vehicle allocation
    # click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["driverVehicle-Allocation_menu"])
    # click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["Allocationfilter_button"])
    #
    # allocation_id = 1
    # for i in range(1):
    #     time.sleep(2)
    #
    #     AddAllocationButton = wait.until(
    #         EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["addAllocation_Button"])))
    #     AddAllocationButton.click()
    #     time.sleep(2)
    #
    #     add_allocation(driver, wait, allocation_id)  # Call the add_allocation function
    #     allocation_id += 1
    #
    # time.sleep(80)
    #
    # # Additional Driver Module Navigation (uncomment if xpaths are available)
    # # click_menu_option_and_wait(driver, By.XPATH, xpaths.ManageShifts_XPATH)
    # # click_menu_option_and_wait(driver, By.XPATH, xpaths.ManageJOBS_XPATHS)
    # # click_menu_option_and_wait(driver, By.XPATH, xpaths.Jobs_Schedule_XPATH)
    # click_menu_option_and_wait(driver, By.XPATH, xpaths.VehicleAllocation_XPATH)
    # click_menu_option_and_wait(driver, By.XPATH, xpaths.ShiftAllocation_XPATH)
    # click_menu_option_and_wait(driver, By.XPATH, xpaths.Fuel_XPATH)
    # click_menu_option_and_wait(driver, By.XPATH, xpaths.Locations_XPATH)
    #
    # # Route addition (Original Route Creation)
    # click_menu_option_and_wait(driver, By.XPATH, xpaths.routedispatch)
    # click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["routeservice"])
    # click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["routefilter_button"])
    #
    # route_id = 1
    # for i in range(1):
    #     time.sleep(3)
    #
    #     AddRouteButton = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["addroute_Button"])))
    #     AddRouteButton.click()
    #     time.sleep(5)
    #
    #     add_route(driver, wait, route_id)  # Call the add_route function
    #     route_id += 1
    #
    # time.sleep(80)
    #
    # # Associating route with vehicle (Original Route Assignment)
    # click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["Dispatch"])
    # click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["selectVehicle_dropdown"])
    # click_menu_option_and_wait(driver, By.CSS_SELECTOR, CSS_SELECTORS["vehicleSelection"])
    #
    # dispatch_id = 1
    # for i in range(1):
    #     time.sleep(3)
    #
    #     DispatchButton = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, CSS_SELECTORS["Dispatch_button"])))
    #     DispatchButton.click()
    #     time.sleep(5)
    #
    #     assign_route(driver, wait, dispatch_id)  # Call the assign_route function
    #     dispatch_id += 1

    # ========== NEW ROUTE PLANNER FUNCTIONALITY ==========

    # print("\n=== Starting Route Planner Creation Process ===")
    #
    # # Navigate to Route & Dispatch
    # click_menu_option_and_wait(driver, By.XPATH, xpaths.routedispatch)
    #
    # # Route Planner Creation
    # route_planner_id = 1
    # for i in range(1):
    #     time.sleep(3)
    #
    #     print(f"Creating Route Plan {route_planner_id}")
    #     success = add_route_planner(driver, wait, route_planner_id)
    #
    #     if success:
    #         print(f"Route Planner {route_planner_id} created successfully")
    #     else:
    #         print(f"Failed to create Route Planner {route_planner_id}")
    #
    #     route_planner_id += 1
    #     time.sleep(10)  # Wait between route creations
    #
    # print("\n=== Route Planner Creation Completed ===")
    # time.sleep(20)  # Wait before starting dispatch
    #
    # print("\n=== Starting Route Dispatch Process ===")
    #
    # # Route Dispatch
    # dispatch_planner_id = 1
    # for i in range(1):
    #     time.sleep(3)
    #
    #     print(f"Dispatching Route Plan {dispatch_planner_id}")
    #     success = add_dispatch_route_planner(driver, wait, dispatch_planner_id)
    #
    #     if success:
    #         print(f"Route Plan {dispatch_planner_id} dispatched successfully")
    #     else:
    #         print(f"Failed to dispatch Route Plan {dispatch_planner_id}")
    #
    #     dispatch_planner_id += 1
    #     time.sleep(10)  # Wait between dispatches
    #
    # print("\n=== Route Dispatch Process Completed ===")
    # time.sleep(20)

    # Assert page title
    assert "HyperNym | Fleet Management System" in driver.title
    print("\n=== ALL TESTS COMPLETED SUCCESSFULLY ===")

