import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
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
Scheduling_XPATH = "/html/body/div[1]/div/div/div/div[1]/aside/div/ul/li[2]/a"
Statistics_XPATH = "/html/body/div[1]/div/div/div[1]/div[1]/aside/div/ul/li[3]/a"
Emission_XPATH = "/html/body/div[1]/div/div/div/div[2]/div[3]/div/ul/li[2]/button"
Comission_XPATH = "/html/body/div[1]/div/div/div/div[2]/div[3]/div/ul/li[1]/button"
Grouping_XPATH = "/html/body/div[1]/div/div/div/div[1]/aside/div/ul/li[4]/a"
UserAccess_XPATH = "/html/body/div[1]/div/div[1]/div[1]/div[1]/aside/div/ul/li[5]/a"
Settings_XPATH = "/html/body/div[1]/div/div/div[1]/div[1]/aside/div/ul/li[6]/a"
Landing_page = "html > body > div:first-of-type > div > div:first-of-type > div > div:first-of-type > aside > div:nth-of-type(2) > div:first-of-type > div > a > svg"
LOGOUT_BUTTON_XPATH = "/html/body/div[1]/div/header/nav/div/div/div[3]/form/ul/li[2]/button"


@pytest.fixture(scope="class")
def setup_class(request):
        # Install ChromeDriver using chromedriver-autoinstaller
        chromedriver_path = install_chromedriver()
        service = ChromeService(executable_path=chromedriver_path)
        driver = webdriver.Chrome(service=service)
        driver.get(URL)
        driver.maximize_window()
        wait = WebDriverWait(driver, 20)

        request.cls.driver = driver
        request.cls.wait = wait
        yield
        driver.quit()

# def setup_driver():
#     # Install ChromeDriver using chromedriver-autoinstaller
#     chromedriver_path = install_chromedriver()
#     service = ChromeService(executable_path=chromedriver_path)
#     driver = webdriver.Chrome(service=service)
#     driver.get(URL)
#     driver.maximize_window()
#     yield driver
#     driver.quit()
@pytest.mark.usefixtures("setup_class")
class TestSBTwinFlow:

    def test_login(self):

        # Enter email
        email = self.wait.until(EC.presence_of_element_located((By.XPATH, EMAIL_XPATH)))
        email.send_keys("asimdeveloper@yopmail.com")
        time.sleep(2)

        # Enter password
        password = self.wait.until(EC.presence_of_element_located((By.XPATH, PASSWORD_XPATH)))
        password.send_keys("Hypernym1234@")
        time.sleep(2)

        # View password
        view_password_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, VIEW_PASSWORD_CSS)))
        ActionChains(self.driver).move_to_element(view_password_button).click().perform()
        time.sleep(2)

        # Click login button
        login_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, LOGIN_BUTTON_XPATH)))
        ActionChains(self.driver).move_to_element(login_button).click().perform()
        time.sleep(2)

        print("Login Succesfully")


    def test_select_building(self):

        # Select building
        select_building = self.wait.until(EC.element_to_be_clickable((By.XPATH, SELECT_BUILDING_XPATH)))
        ActionChains(self.driver).move_to_element(select_building).click().perform()
        time.sleep(2)

        # Scroll to the bottom of the page
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

        # Scroll back to the top of the page
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        print("building is present and clickable")

    def test_navigation_to_scheduling(self):

        # Hover over the side navigation
        side_nav = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "html > body > div:first-of-type > div > div > div:first-of-type > div:first-of-type > aside > div > svg > path")))
        ActionChains(self.driver).move_to_element(side_nav).click().perform()
        time.sleep(2)

        # Click Scheduling
        schedule_button = self.wait.until(EC.presence_of_element_located((By.XPATH, Scheduling_XPATH)))
        ActionChains(self.driver).move_to_element(schedule_button).click().perform()
        time.sleep(2)

        # Scroll to the bottom of the page
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

        # Scroll back to the top of the page
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        print("Scheduling is present and clickable")

    def test_navigation_to_statistics(self):

        # Hover over the side navigation
        side_nav = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "html > body > div:first-of-type > div > div > div:first-of-type > div:first-of-type > aside > div > svg > path")))
        ActionChains(self.driver).move_to_element(side_nav).click().perform()
        time.sleep(2)

        # Click Statistics
        statistics_button = self.wait.until(EC.presence_of_element_located((By.XPATH, Statistics_XPATH)))
        ActionChains(self.driver).move_to_element(statistics_button).click().perform()
        time.sleep(2)

        # Scroll to the bottom of the page
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

        # Scroll back to the top of the page
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        print("statistic page is present and clickable")

    def test_click_to_emission(self):
        # emission graphs
        emission_graphs = self.wait.until(EC.element_to_be_clickable((By.XPATH, Emission_XPATH)))
        ActionChains(self.driver).move_to_element(emission_graphs).click().perform()
        time.sleep(2)
        # Scroll to the bottom of the Stats page
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        # Scroll back to the top of the page
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        print("emission graphs are present")

    def test_click_to_comission(self):
        # comission graphs
        Comission_graphs = self.wait.until(EC.element_to_be_clickable((By.XPATH, Comission_XPATH)))
        ActionChains(self.driver).move_to_element(Comission_graphs).click().perform()
        time.sleep(2)

        print("comission graphs are present")


    def test_navigate_to_groups(self):

        # Hover over the side navigation.
        side_nav = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR,
                                                              "html > body > div:first-of-type > div > div > div > div:first-of-type > aside > div > svg > path")))
        ActionChains(self.driver).move_to_element(side_nav).click().perform()
        time.sleep(2)

        # Groups tab
        groups = self.wait.until(EC.presence_of_element_located((By.XPATH, Grouping_XPATH)))
        ActionChains(self.driver).move_to_element(groups).click().perform()
        time.sleep(2)
        # Scroll to the bottom of the Stats page
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        # Scroll back to the top of the page
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        print("groups page is present")


    def test_navigate_to_UserAccess(self):

        # Hover over the side navigation.
        side_nav = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR,
                                                              "html > body > div:first-of-type > div > div:first-of-type > div:first-of-type > div:first-of-type > aside > div > svg > path")))
        ActionChains(self.driver).move_to_element(side_nav).click().perform()
        time.sleep(2)

        user_access = self.wait.until(EC.presence_of_element_located((By.XPATH, UserAccess_XPATH)))
        ActionChains(self.driver).move_to_element(user_access).click().perform()
        time.sleep(2)

        # Scroll to the bottom of the Stats page
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        # Scroll back to the top of the page
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        print("User access page is present")

    def test_navigate_to_settings(self):
        # Hover over the side navigation.
        side_nav = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR,
                                                              "html > body > div:first-of-type > div > div > div:first-of-type > div:first-of-type > aside > div > svg > path")))
        ActionChains(self.driver).move_to_element(side_nav).click().perform()
        time.sleep(2)

        settings = self.wait.until(EC.presence_of_element_located((By.XPATH, Settings_XPATH)))
        ActionChains(self.driver).move_to_element(settings).click().perform()
        time.sleep(2)

        # Scroll to the bottom of the Stats page
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        # Scroll back to the top of the page
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        print("Settings tab is present and clickable")

    def test_navigate_to_Home(self):
        # Hover over the side navigation.
        side_nav = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR,
                                                              "html > body > div:first-of-type > div > div > div > div:first-of-type > aside > div > svg > path")))
        ActionChains(self.driver).move_to_element(side_nav).click().perform()
        time.sleep(2)

        # move back to home page
        Home_Button = self.wait.until(EC.element_to_be_clickable((By.XPATH, Home_XPATH)))
        ActionChains(self.driver).move_to_element(Home_Button).click().perform()
        time.sleep(2)

        # Navigate back to the previous page
        # driver.back()
        # time.sleep(2)
        print("Building home page is present")

    def test_rollback_to_LandingPage(self):
        Landing = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, Landing_page)))
        ActionChains(self.driver).move_to_element(Landing).click().perform()
        time.sleep(2)

        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)

        print("Landing page appeared successfully")

    def test_logout(self):
        # Click logout button
        logout_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, LOGOUT_BUTTON_XPATH)))
        ActionChains(self.driver).move_to_element(logout_button).click().perform()
        time.sleep(2)

        # Assert successful logout
        assert "SB HN" in self.driver.title  # Modify according to the actual title after logout
