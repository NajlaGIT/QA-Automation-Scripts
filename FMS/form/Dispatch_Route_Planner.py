# form/Dispatch_Route_Planner.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import xpaths
import time
import traceback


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


def print_available_buttons(driver):
    """Debug function to print available buttons"""
    buttons = driver.find_elements(By.XPATH, "//button")
    print("Available buttons:")
    for i, btn in enumerate(buttons):
        if btn.text.strip():
            print(f"Button {i}: '{btn.text}' - class: {btn.get_attribute('class')}")


def navigate_to_route_planner(driver, wait):
    """Navigate to Route Planner page"""
    try:
        # Navigate to Route Planner
        route_planner_selectors = [xpaths.ROUTE_PLANNER_XPATH,xpaths.ROUTE_PLANNER_ALT_XPATH]

        if not wait_and_click_multiple(driver, route_planner_selectors, wait_time=10):
            print("Failed to click Route Planner")
            return False

        # Wait for Route Planner page to load
        try:
            WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.XPATH, xpaths.TOTAL_DELIVERIES_XPATH))
            )
            print("Route Planner page loaded successfully")
            time.sleep(3)
            return True
        except:
            print("Route Planner page failed to load")
            return False

    except Exception as e:
        print(f"Error navigating to Route Planner: {e}")
        return False


def dispatch_islamabad_route(driver, wait, route_name="Islamabad"):
    """
    Dispatch a specific route (default: Islamabad)

    Args:
        driver: WebDriver instance
        wait: WebDriverWait instance
        route_name: Name of the route to dispatch (default: "Islamabad")
    """
    try:
        print(f"Looking for '{route_name}' route to dispatch...")

        # Click Dispatch button for the specified route
        dispatch_selectors = [
            xpaths.DISPATCH_BUTTON_XPATH,
            xpaths.DISPATCH_ALT_XPATH,
            xpaths.DISPATCH_ALT2_XPATH,
            f"//td[contains(text(), '{route_name}')]/following-sibling::td//button[contains(text(), 'Dispatch')]",
            f"//tr[td[contains(text(), '{route_name}')]]//button[contains(text(), 'Dispatch')]"
        ]

        if not wait_and_click_multiple(driver, dispatch_selectors):
            print(f"Dispatch button for {route_name} route not found")
            # Debug: Print available routes
            routes = driver.find_elements(By.XPATH, "//table//tr/td[1]")
            print("Available routes:")
            for r in routes:
                if r.text.strip():
                    print(f"- {r.text}")
            return False

        print(f"Clicked Dispatch for {route_name} route")

        # Wait for Confirm Route Plan page
        try:
            confirm_selectors = [
                xpaths.CONFIRM_ROUTE_PLAN_XPATH,
                xpaths.CONFIRM_ROUTE_PLAN_ALT_XPATH
            ]

            for selector in confirm_selectors:
                try:
                    WebDriverWait(driver, 15).until(
                        EC.presence_of_element_located((By.XPATH, selector))
                    )
                    print("Confirm Route Plan page loaded")
                    break
                except:
                    continue
            else:
                print("Confirm Route Plan page detection failed")
        except Exception as e:
            print(f"Error waiting for Confirm Route Plan: {e}")

        time.sleep(3)

        # Click Calculate button
        print("Looking for Calculate button...")
        calculate_selectors = [
            xpaths.CALCULATE_BUTTON_XPATH,
            xpaths.CALCULATE_ALT_XPATH,
            xpaths.CALCULATE_INPUT_XPATH
        ]

        if not wait_and_click_multiple(driver, calculate_selectors):
            print("Calculate button not found")
            print_available_buttons(driver)
            return False

        print("Calculate button clicked successfully")
        time.sleep(5)

        # Click final Dispatch button
        print("Looking for final Dispatch button...")
        final_dispatch_selectors = [
            xpaths.FINAL_DISPATCH_XPATH,
            xpaths.FINAL_DISPATCH_ALT_XPATH
        ]

        if wait_and_click_multiple(driver, final_dispatch_selectors):
            print(f"Route dispatch process completed successfully for {route_name}!")
            return True
        else:
            print("Final Dispatch button not found")
            print_available_buttons(driver)
            return False

    except Exception as e:
        print(f"Error occurred during dispatch: {e}")
        traceback.print_exc()
        return False


def dispatch_multiple_routes(driver, wait, route_names=None):
    """
    Dispatch multiple routes

    Args:
        driver: WebDriver instance
        wait: WebDriverWait instance
        route_names: List of route names to dispatch (default: ["Islamabad"])
    """
    if route_names is None:
        route_names = ["Islamabad"]

    success_count = 0

    for route_name in route_names:
        print(f"\n--- Dispatching Route: {route_name} ---")

        # Navigate to Route Planner for each dispatch
        if not navigate_to_route_planner(driver, wait):
            print(f"Failed to navigate to Route Planner for {route_name}")
            continue

        # Dispatch the route
        if dispatch_islamabad_route(driver, wait, route_name):
            success_count += 1
            print(f"Successfully dispatched {route_name}")
        else:
            print(f"Failed to dispatch {route_name}")

        time.sleep(3)  # Wait between dispatches

    print(f"\nDispatch Summary: {success_count}/{len(route_names)} routes dispatched successfully")
    return success_count == len(route_names)


def add_dispatch_route_planner(driver, wait, dispatch_id):
    """
    Main function to be called from test_fms.py for dispatching routes

    Args:
        driver: WebDriver instance
        wait: WebDriverWait instance
        dispatch_id: ID for tracking (can be used for naming or logging)
    """
    try:
        print(f"\n=== Starting Route Dispatch Process (ID: {dispatch_id}) ===")

        # First navigate to Route Planner
        if not navigate_to_route_planner(driver, wait):
            print("Failed to navigate to Route Planner")
            return False

        # Dispatch routes (you can modify the list of routes as needed)
        route_names = ["Islamabad"]  # Add more route names if needed

        success = dispatch_multiple_routes(driver, wait, route_names)

        if success:
            print(f"All routes dispatched successfully (ID: {dispatch_id})")
        else:
            print(f"Some routes failed to dispatch (ID: {dispatch_id})")

        return success

    except Exception as e:
        print(f"Error in add_dispatch_route_planner: {e}")
        traceback.print_exc()
        return False