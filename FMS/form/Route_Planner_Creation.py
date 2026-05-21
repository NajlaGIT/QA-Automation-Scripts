# form/Route_Planner_Creation.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from config import xpaths
import time


def wait_and_click_multiple(driver, xpath_list, wait_time=5):
    """Helper function to try multiple XPath options"""
    for xpath in xpath_list:
        try:
            element = WebDriverWait(driver, wait_time).until(EC.element_to_be_clickable((By.XPATH, xpath)))
            driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)
            time.sleep(1)
            try:
                element.click()
            except:
                driver.execute_script("arguments[0].click();", element)
            return True
        except:
            continue
    return False


def fill_location_with_delivery_size(driver, location_num, location_value, delivery_size):
    """Helper function to fill location fields and delivery size"""
    # Fill location
    location_selectors = [
        f"//input[@placeholder='Search Location' and ancestor::*[contains(text(), 'Location #{location_num}')]]",
        f"(//input[@placeholder='Search Location'])[{location_num}]",
        f"//div[contains(text(), 'Location #{location_num}')]//following-sibling::*//input[@placeholder='Search Location']",
        f"//div[text()='Location #{location_num}']//parent::*//input[@placeholder='Search Location']"
    ]

    location_filled = False
    for selector in location_selectors:
        try:
            field = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, selector)))
            field.clear()
            field.send_keys(location_value)
            print(f"Entered '{location_value}' in Location #{location_num}")

            # Wait for suggestions and click first one
            time.sleep(2)
            suggestion_selectors = [
                xpaths.LOCATION_SUGGESTION_XPATH,
                xpaths.LOCATION_SUGGESTION_ALT_XPATH
            ]

            for sugg_selector in suggestion_selectors:
                try:
                    suggestion = WebDriverWait(driver, 3).until(EC.element_to_be_clickable((By.XPATH, sugg_selector)))
                    suggestion.click()
                    print(f"Selected suggestion for {location_value}")
                    location_filled = True
                    break
                except:
                    continue

            if not location_filled:
                # Fallback to Tab key
                field.send_keys(Keys.TAB)
                print(f"Used Tab for {location_value}")
                location_filled = True
            break
        except:
            continue

    if not location_filled:
        print(f"Location #{location_num} field not found")
        return False

    # Fill delivery size
    time.sleep(1)
    delivery_size_selectors = [
        f"//div[contains(text(), 'Location #{location_num}')]//following-sibling::*//input[@placeholder='Ton']",
        f"//div[text()='Location #{location_num}']//parent::*//input[@placeholder='Ton']",
        f"(//input[@placeholder='Ton'])[{location_num}]",
        f"//label[text()='Location #{location_num}']//following::input[@placeholder='Ton'][1]"
    ]

    for selector in delivery_size_selectors:
        try:
            size_field = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, selector)))
            size_field.clear()
            size_field.send_keys(str(delivery_size))
            print(f"Entered delivery size '{delivery_size}' for Location #{location_num}")
            return True
        except:
            continue

    print(f"Delivery size field for Location #{location_num} not found")
    return False


def select_optimize_by_distance(driver):
    """Helper function to select Distance/Time from optimize dropdown"""
    try:
        # Click optimize dropdown
        optimize_dropdown_selectors = [
            xpaths.OPTIMIZE_DROPDOWN_XPATH,
            xpaths.OPTIMIZE_DROPDOWN_ALT_XPATH,
            "//div[contains(@class, 'dropdown')]//button[contains(text(), 'Cost')]"
        ]

        for selector in optimize_dropdown_selectors:
            try:
                dropdown = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, selector)))
                dropdown.click()
                print("Clicked optimize dropdown")
                time.sleep(1)
                break
            except:
                continue

        # Select Distance/Time option
        distance_option_selectors = [
            xpaths.DISTANCE_OPTION_XPATH,
            xpaths.DISTANCE_OPTION_ALT_XPATH,
            "//li[contains(text(), 'Distance')]",
            "//div[contains(text(), 'Distance / Time')]"
        ]

        for selector in distance_option_selectors:
            try:
                option = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, selector)))
                option.click()
                print("Selected Distance/Time optimization")
                return True
            except:
                continue

        print("Could not find Distance/Time option")
        return False

    except Exception as e:
        print(f"Error selecting Distance optimization: {e}")
        return False


def create_route_plan(driver, wait, route_name, locations_data, optimize_by_distance=False):
    """
    Create a route plan with given parameters

    Args:
        driver: WebDriver instance
        wait: WebDriverWait instance
        route_name: Name of the route
        locations_data: List of tuples (location_value, delivery_size)
        optimize_by_distance: Boolean to optimize by distance/time instead of cost
    """
    try:
        print(f"Creating route: {route_name}")

        # Navigate to Route Planner
        route_planner_selectors = [
            xpaths.ROUTE_PLANNER_XPATH,
            xpaths.ROUTE_PLANNER_ALT_XPATH
        ]

        if not wait_and_click_multiple(driver, route_planner_selectors):
            print("Failed to click Route Planner")
            return False

        # Wait for Route Planner page
        try:
            WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.XPATH, xpaths.TOTAL_DELIVERIES_XPATH)))
            print("Route Planner page loaded")
        except:
            print("Route Planner page loading failed")
            return False

        time.sleep(2)

        # Click Filter button
        filter_selectors = [xpaths.FILTER_BUTTON_XPATH]
        if not wait_and_click_multiple(driver, filter_selectors):
            print("Failed to click Filter button")
            return False

        time.sleep(3)

        # Click Create Route Plan
        create_route_selectors = [
            xpaths.CREATE_ROUTE_PLAN_XPATH,
            xpaths.CREATE_ROUTE_PLAN_ALT_XPATH
        ]
        if not wait_and_click_multiple(driver, create_route_selectors):
            print("Failed to click Create Route Plan button")
            return False

        # Wait for modal
        try:
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, xpaths.ROUTE_NAME_INPUT_XPATH)))
            time.sleep(3)
        except:
            print("Route creation modal not found")
            return False

        # Fill route name
        try:
            name_field = driver.find_element(By.XPATH, xpaths.ROUTE_NAME_INPUT_XPATH)
            name_field.clear()
            name_field.send_keys(route_name)
            print(f"Entered route name: {route_name}")
        except Exception as e:
            print(f"Failed to enter route name: {e}")
            return False

        # Select optimization type if requested
        if optimize_by_distance:
            select_optimize_by_distance(driver)
            time.sleep(2)

        # Fill locations
        for i, (location_value, delivery_size) in enumerate(locations_data, 1):
            if i > 2:  # Need to add stop for location 3 and beyond
                add_stop_selectors = [
                    xpaths.ADD_STOP_BUTTON_XPATH,
                    xpaths.ADD_STOP_ALT_XPATH
                ]
                if wait_and_click_multiple(driver, add_stop_selectors):
                    time.sleep(3)
                else:
                    print(f"Failed to add stop for location {i}")
                    continue

            fill_location_with_delivery_size(driver, i, location_value, delivery_size)
            time.sleep(2)

        time.sleep(3)

        # Save route
        save_selectors = [
            xpaths.SAVE_BUTTON_XPATH,
            xpaths.SAVE_ALT_XPATH
        ]
        if not wait_and_click_multiple(driver, save_selectors):
            print("Failed to click Save button")
            return False

        # Handle success dialog
        time.sleep(3)
        ok_selectors = [
            xpaths.OK_BUTTON_XPATH,
            xpaths.OK_ALT_XPATH
        ]
        wait_and_click_multiple(driver, ok_selectors, wait_time=5)

        print(f"Route '{route_name}' created successfully!")
        return True

    except Exception as e:
        print(f"Error creating route plan: {e}")
        return False


def add_route_planner(driver, wait, route_id):
    """
    Function to create multiple route plans for testing
    """
    # Example locations data: [(location, delivery_size), ...]
    locations_data_cost = [
        ("g10", 10),
        ("g11", 20),
        ("g13", 30)
    ]

    locations_data_distance = [
        ("g10", 10),
        ("g11", 20),
        ("g13", 30)
    ]

    # Create first route with cost optimization (default)
    success1 = create_route_plan(
        driver,
        wait,
        f"Islamabad_Cost_{route_id}",
        locations_data_cost,
        optimize_by_distance=False
    )

    time.sleep(5)

    # Create second route with distance optimization
    success2 = create_route_plan(
        driver,
        wait,
        f"Islamabad_Distance_{route_id}",
        locations_data_distance,
        optimize_by_distance=True
    )

    return success1 and success2# form/Route_Planner_Creation.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from config import xpaths
import time


def wait_and_click_multiple(driver, xpath_list, wait_time=5):
    """Helper function to try multiple XPath options"""
    for xpath in xpath_list:
        try:
            element = WebDriverWait(driver, wait_time).until(EC.element_to_be_clickable((By.XPATH, xpath)))
            driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)
            time.sleep(1)
            try:
                element.click()
            except:
                driver.execute_script("arguments[0].click();", element)
            return True
        except:
            continue
    return False


def fill_location_with_delivery_size(driver, location_num, location_value, delivery_size):
    """Helper function to fill location fields and delivery size"""
    # Fill location
    location_selectors = [
        f"//input[@placeholder='Search Location' and ancestor::*[contains(text(), 'Location #{location_num}')]]",
        f"(//input[@placeholder='Search Location'])[{location_num}]",
        f"//div[contains(text(), 'Location #{location_num}')]//following-sibling::*//input[@placeholder='Search Location']",
        f"//div[text()='Location #{location_num}']//parent::*//input[@placeholder='Search Location']"
    ]

    location_filled = False
    for selector in location_selectors:
        try:
            field = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, selector)))
            field.clear()
            field.send_keys(location_value)
            print(f"Entered '{location_value}' in Location #{location_num}")

            # Wait for suggestions and click first one
            time.sleep(2)
            suggestion_selectors = [
                xpaths.LOCATION_SUGGESTION_XPATH,
                xpaths.LOCATION_SUGGESTION_ALT_XPATH
            ]

            for sugg_selector in suggestion_selectors:
                try:
                    suggestion = WebDriverWait(driver, 3).until(EC.element_to_be_clickable((By.XPATH, sugg_selector)))
                    suggestion.click()
                    print(f"Selected suggestion for {location_value}")
                    location_filled = True
                    break
                except:
                    continue

            if not location_filled:
                # Fallback to Tab key
                field.send_keys(Keys.TAB)
                print(f"Used Tab for {location_value}")
                location_filled = True
            break
        except:
            continue

    if not location_filled:
        print(f"Location #{location_num} field not found")
        return False

    # Fill delivery size
    time.sleep(1)
    delivery_size_selectors = [
        f"//div[contains(text(), 'Location #{location_num}')]//following-sibling::*//input[@placeholder='Ton']",
        f"//div[text()='Location #{location_num}']//parent::*//input[@placeholder='Ton']",
        f"(//input[@placeholder='Ton'])[{location_num}]",
        f"//label[text()='Location #{location_num}']//following::input[@placeholder='Ton'][1]"
    ]

    for selector in delivery_size_selectors:
        try:
            size_field = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, selector)))
            size_field.clear()
            size_field.send_keys(str(delivery_size))
            print(f"Entered delivery size '{delivery_size}' for Location #{location_num}")
            return True
        except:
            continue

    print(f"Delivery size field for Location #{location_num} not found")
    return False


def select_optimize_by_distance(driver):
    """Helper function to select Distance/Time from optimize dropdown"""
    try:
        # Click optimize dropdown
        optimize_dropdown_selectors = [
            xpaths.OPTIMIZE_DROPDOWN_XPATH,
            xpaths.OPTIMIZE_DROPDOWN_ALT_XPATH,
            "//div[contains(@class, 'dropdown')]//button[contains(text(), 'Cost')]"
        ]

        for selector in optimize_dropdown_selectors:
            try:
                dropdown = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, selector)))
                dropdown.click()
                print("Clicked optimize dropdown")
                time.sleep(1)
                break
            except:
                continue

        # Select Distance/Time option
        distance_option_selectors = [
            xpaths.DISTANCE_OPTION_XPATH,
            xpaths.DISTANCE_OPTION_ALT_XPATH,
            "//li[contains(text(), 'Distance')]",
            "//div[contains(text(), 'Distance / Time')]"
        ]

        for selector in distance_option_selectors:
            try:
                option = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, selector)))
                option.click()
                print("Selected Distance/Time optimization")
                return True
            except:
                continue

        print("Could not find Distance/Time option")
        return False

    except Exception as e:
        print(f"Error selecting Distance optimization: {e}")
        return False


def create_route_plan(driver, wait, route_name, locations_data, optimize_by_distance=False):
    """
    Create a route plan with given parameters

    Args:
        driver: WebDriver instance
        wait: WebDriverWait instance
        route_name: Name of the route
        locations_data: List of tuples (location_value, delivery_size)
        optimize_by_distance: Boolean to optimize by distance/time instead of cost
    """
    try:
        print(f"Creating route: {route_name}")

        # Navigate to Route Planner
        route_planner_selectors = [
            xpaths.ROUTE_PLANNER_XPATH,
            xpaths.ROUTE_PLANNER_ALT_XPATH
        ]

        if not wait_and_click_multiple(driver, route_planner_selectors):
            print("Failed to click Route Planner")
            return False

        # Wait for Route Planner page
        try:
            WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.XPATH, xpaths.TOTAL_DELIVERIES_XPATH)))
            print("Route Planner page loaded")
        except:
            print("Route Planner page loading failed")
            return False

        time.sleep(2)

        # Click Filter button
        filter_selectors = [xpaths.FILTER_BUTTON_XPATH]
        if not wait_and_click_multiple(driver, filter_selectors):
            print("Failed to click Filter button")
            return False

        time.sleep(3)

        # Click Create Route Plan
        create_route_selectors = [
            xpaths.CREATE_ROUTE_PLAN_XPATH,
            xpaths.CREATE_ROUTE_PLAN_ALT_XPATH
        ]
        if not wait_and_click_multiple(driver, create_route_selectors):
            print("Failed to click Create Route Plan button")
            return False

        # Wait for modal
        try:
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, xpaths.ROUTE_NAME_INPUT_XPATH)))
            time.sleep(3)
        except:
            print("Route creation modal not found")
            return False

        # Fill route name
        try:
            name_field = driver.find_element(By.XPATH, xpaths.ROUTE_NAME_INPUT_XPATH)
            name_field.clear()
            name_field.send_keys(route_name)
            print(f"Entered route name: {route_name}")
        except Exception as e:
            print(f"Failed to enter route name: {e}")
            return False

        # Select optimization type if requested
        if optimize_by_distance:
            select_optimize_by_distance(driver)
            time.sleep(2)

        # Fill locations
        for i, (location_value, delivery_size) in enumerate(locations_data, 1):
            if i > 2:  # Need to add stop for location 3 and beyond
                add_stop_selectors = [
                    xpaths.ADD_STOP_BUTTON_XPATH,
                    xpaths.ADD_STOP_ALT_XPATH
                ]
                if wait_and_click_multiple(driver, add_stop_selectors):
                    time.sleep(3)
                else:
                    print(f"Failed to add stop for location {i}")
                    continue

            fill_location_with_delivery_size(driver, i, location_value, delivery_size)
            time.sleep(2)

        time.sleep(3)

        # Save route
        save_selectors = [
            xpaths.SAVE_BUTTON_XPATH,
            xpaths.SAVE_ALT_XPATH
        ]
        if not wait_and_click_multiple(driver, save_selectors):
            print("Failed to click Save button")
            return False

        # Handle success dialog
        time.sleep(3)
        ok_selectors = [
            xpaths.OK_BUTTON_XPATH,
            xpaths.OK_ALT_XPATH
        ]
        wait_and_click_multiple(driver, ok_selectors, wait_time=5)

        print(f"Route '{route_name}' created successfully!")
        return True

    except Exception as e:
        print(f"Error creating route plan: {e}")
        return False


def add_route_planner(driver, wait, route_id):
    """
    Function to create multiple route plans for testing
    """
    # Example locations data: [(location, delivery_size), ...]
    locations_data_cost = [
        ("g10", 10),
        ("g11", 20),
        ("g13", 30)
    ]

    locations_data_distance = [
        ("g10", 10),
        ("g11", 20),
        ("g13", 30)
    ]

    # Create first route with cost optimization (default)
    success1 = create_route_plan(
        driver,
        wait,
        f"Islamabad_Cost_{route_id}",
        locations_data_cost,
        optimize_by_distance=False
    )

    time.sleep(5)

    # Create second route with distance optimization
    success2 = create_route_plan(
        driver,
        wait,
        f"Islamabad_Distance_{route_id}",
        locations_data_distance,
        optimize_by_distance=True
    )

    return success1 and success2
    return success1 and success2