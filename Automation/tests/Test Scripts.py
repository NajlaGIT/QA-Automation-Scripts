from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("https://fms-staging.hypernymbiz.com/")
wait = WebDriverWait(driver, 10)
driver.maximize_window()
# Test case for Invalid inputs
def tc_01():

    email = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/div[1]/input")))
    email.send_keys("vfqfmsnajla@yopmail.com")
    password = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/div[2]/div[1]/input")))
    password.send_keys("Aa123456@")

    login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/button")))
    login_button.click()

    ok_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button.swal2-confirm.swal2-styled')))
    ok_button.click()

    # Test case for Valid inputs
    email = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/div[1]/input")))
    email.clear()
    email.send_keys("fmshnchatbotmh2612@yopmail.com")

    password = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/div[2]/div[1]/input")))
    password.clear()
    password.send_keys("Aa123456@")

    login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/button")))
    login_button.click()
    time.sleep(10)

    wait.until(EC.url_contains("dashboard"))
    time.sleep(10)

    fleet_mod = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/div[1]/div[3]/a/span/span[3]")))
    fleet_mod.click()
    time.sleep(5)

    driver_mod = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/div[1]/div[5]/a/span/span[3]")))
    driver_mod.click()
    time.sleep(5)

    manage_driver_mod = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/div[1]/div[5]/div/div[1]/span/a/span/span[3]")))
    manage_driver_mod.click()
    time.sleep(5)

    fuel_fillup_mod = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/div[1]/div[5]/div/div[7]/span/a/span/span[3]")))
    fuel_fillup_mod.click()
    time.sleep(5)

    violations_mod = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/div[1]/div[7]/a/span/span[3]")))
    violations_mod.click()
    time.sleep(5)

    violation_tab_mod = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/div[1]/div[7]/div/div/span/a/span/span[3]")))
    violation_tab_mod.click()
    time.sleep(5)

    document_audit_mod = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/div[1]/div[10]/a/span/span[3]")))
    document_audit_mod.click()
    time.sleep(5)

    audit_mod = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/div[1]/div[10]/div/div[2]/span/a/span/span[3]")))
    audit_mod.click()
    time.sleep(5)

    profile_icon = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/app-header/nav/div[2]/div[1]/ul[2]/li[7]/a/span/img")))
    profile_icon.click()
    time.sleep(5)

    logout = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/app-header/nav/div[2]/div[1]/ul[2]/li[7]/ul/li[2]/a")))
    logout.click()
    time.sleep(5)

tc_01()
time.sleep(10)
driver.quit()

