import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from chromedriver_autoinstaller import install as install_chromedriver


# Define constants for XPaths and CSS Selectors
URL = "https://new-app-sbtwin-uae.azurewebsites.net/"
EMAIL_XPATH = "/html/body/div[1]/div/div/div/div/div/div/form/div[1]/input"
PASSWORD_XPATH = "/html/body/div[1]/div/div/div/div/div/div/form/div[2]/input"
VIEW_PASSWORD_CSS = "html > body > div:first-of-type > div > div > div > div > div > div > form > div:nth-of-type(2) > div > svg"
LOGIN_BUTTON_XPATH = "/html/body/div[1]/div/div/div/div/div/div/form/button"
SELECT_BUILDING_XPATH = "/html/body/div[1]/div/section/div/div/div/div[3]/div/div/div/div/div/button"
Side_Navigation = "html > body > div:first-of-type > div > div:first-of-type > div:nth-of-type(2) > div:first-of-type > aside > div:first-of-type > svg > path"
Home_XPATH = "/html/body/div[1]/div/div/div/div[1]/aside/div/ul/li[1]/a"
Scheduling = "/html/body/div[1]/div/div/div/div[1]/aside/div/ul/li[2]/a"
Statistics = "/html/body/div[1]/div/div/div[1]/div[1]/aside/div/ul/li[3]/a"
Emission_XPATH = "/html/body/div[1]/div/div/div/div[2]/div[3]/div/ul/li[2]/button"
Comission_XPATH = "/html/body/div[1]/div/div/div/div[2]/div[3]/div/ul/li[1]/button"
Grouping_XPATH = "/html/body/div[1]/div/div/div/div[1]/aside/div/ul/li[4]/a"
UserAccess_XPATH = "/html/body/div[1]/div/div[1]/div[1]/div[1]/aside/div/ul/li[5]/a"
Settings_XPATH = "/html/body/div[1]/div/div/div[1]/div[1]/aside/div/ul/li[6]/a"
Landing_page = "html > body > div:first-of-type > div > div:first-of-type > div > div:first-of-type > aside > div:nth-of-type(2) > div:first-of-type > div > a > svg"
LOGOUT_BUTTON_XPATH = "/html/body/div[1]/div/header/nav/div/div/div[3]/form/ul/li[2]/button"


@pytest.fixture()
def fixture_setup():
    # Install ChromeDriver using chromedriver-autoinstaller
    chromedriver_path = install_chromedriver()
    service = ChromeService(executable_path=chromedriver_path)
    driver = webdriver.Chrome(service=service)
    driver.get(URL)
    driver.maximize_window()
    yield driver
    driver.quit()

def test_Sb_Twin(fixture_setup):
    driver = fixture_setup
    wait = WebDriverWait(driver, 20)

    try:

        print("Current URL:", driver.current_url)

        # Enter email
        email = wait.until(EC.presence_of_element_located((By.XPATH, EMAIL_XPATH)))
        print("Email input found.")
        email.send_keys("asimdeveloper@yopmail.com")
        time.sleep(2)

        # Enter password
        password = wait.until(EC.presence_of_element_located((By.XPATH, PASSWORD_XPATH)))
        print("Password input found.")
        password.send_keys("Hypernym1234@")
        time.sleep(2)

        # View password
        view_password_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, VIEW_PASSWORD_CSS)))
        print("View password button found.")
        ActionChains(driver).move_to_element(view_password_button).click().perform()
        time.sleep(2)

        # Click login button
        login_button = wait.until(EC.element_to_be_clickable((By.XPATH, LOGIN_BUTTON_XPATH)))
        print("Login button found.")
        ActionChains(driver).move_to_element(login_button).click().perform()
        time.sleep(2)

        # Select building
        select_building = wait.until(EC.element_to_be_clickable((By.XPATH, SELECT_BUILDING_XPATH)))
        ActionChains(driver).move_to_element(select_building).click().perform()
        time.sleep(2)

        # Scroll to the bottom of the page
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

        # Scroll back to the top of the page
        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        # Hover over the side navigation.
        side_nav = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "html > body > div:first-of-type > div > div > div:first-of-type > div:first-of-type > aside > div > svg > path")))
        ActionChains(driver).move_to_element(side_nav).click().perform()
        time.sleep(2)

        Schedule = wait.until(EC.presence_of_element_located((By.XPATH, Scheduling)))
        ActionChains(driver).move_to_element(Schedule).click().perform()
        time.sleep(2)


        # Hover over the side navigation.
        side_nav = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "html > body > div:first-of-type > div > div > div:first-of-type > div:first-of-type > aside > div > svg > path")))
        ActionChains(driver).move_to_element(side_nav).click().perform()
        time.sleep(2)

        # move to statistics page
        statistics_Button = wait.until(EC.element_to_be_clickable((By.XPATH, Statistics)))
        ActionChains(driver).move_to_element(statistics_Button).click().perform()
        time.sleep(2)

        # Scroll to the bottom of the Stats page
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

        # Scroll back to the top of the page
        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        # emission graphs
        emission_graphs = wait.until(EC.element_to_be_clickable((By.XPATH, Emission_XPATH)))
        ActionChains(driver).move_to_element(emission_graphs).click().perform()
        time.sleep(2)
        # Scroll to the bottom of the Stats page
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        # Scroll back to the top of the page
        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        #comission graphs
        Comission_graphs = wait.until(EC.element_to_be_clickable((By.XPATH, Comission_XPATH)))
        ActionChains(driver).move_to_element(Comission_graphs).click().perform()
        time.sleep(2)

        # Hover over the side navigation.
        side_nav = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR,"html > body > div:first-of-type > div > div > div > div:first-of-type > aside > div > svg > path")))
        ActionChains(driver).move_to_element(side_nav).click().perform()
        time.sleep(2)

        # Groups tab
        groups = wait.until(EC.presence_of_element_located((By.XPATH, Grouping_XPATH)))
        ActionChains(driver).move_to_element(groups).click().perform()
        time.sleep(2)
        # Scroll to the bottom of the Stats page
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        # Scroll back to the top of the page
        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        # Hover over the side navigation.
        side_nav = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "html > body > div:first-of-type > div > div:first-of-type > div:first-of-type > div:first-of-type > aside > div > svg > path")))
        ActionChains(driver).move_to_element(side_nav).click().perform()
        time.sleep(2)

        user_access = wait.until(EC.presence_of_element_located((By.XPATH, UserAccess_XPATH)))
        ActionChains(driver).move_to_element(user_access).click().perform()
        time.sleep(2)

        # Scroll to the bottom of the Stats page
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        # Scroll back to the top of the page
        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        # Hover over the side navigation.
        side_nav = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR,
        "html > body > div:first-of-type > div > div > div:first-of-type > div:first-of-type > aside > div > svg > path")))
        ActionChains(driver).move_to_element(side_nav).click().perform()
        time.sleep(2)

        settings = wait.until(EC.presence_of_element_located((By.XPATH, Settings_XPATH)))
        ActionChains(driver).move_to_element(settings).click().perform()
        time.sleep(2)

        # Scroll to the bottom of the Stats page
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        # Scroll back to the top of the page
        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        # Hover over the side navigation.
        side_nav = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR,
        "html > body > div:first-of-type > div > div > div > div:first-of-type > aside > div > svg > path")))
        ActionChains(driver).move_to_element(side_nav).click().perform()
        time.sleep(2)

        # move back to home page
        Home_Button = wait.until(EC.element_to_be_clickable((By.XPATH, Home_XPATH)))
        ActionChains(driver).move_to_element(Home_Button).click().perform()
        time.sleep(2)

        # Navigate back to the previous page
        #driver.back()
        #time.sleep(2)

        Landing = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, Landing_page)))
        ActionChains(driver).move_to_element(Landing).click().perform()
        time.sleep(2)

        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        # Click logout button
        logout_button = wait.until(EC.element_to_be_clickable((By.XPATH, LOGOUT_BUTTON_XPATH)))
        print("Logged out.")
        ActionChains(driver).move_to_element(logout_button).click().perform()
        time.sleep(2)

        # Assert page title
        assert "SB HN" in driver.title
    except Exception as e:
        print(f"An error occurred: {e}")
        raise
