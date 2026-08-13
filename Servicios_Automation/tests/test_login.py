from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from dotenv import load_dotenv
from utils.logger import log_step
import os
import time

load_dotenv()


def test_admin_login(driver):

    email = os.getenv("SERVICIOS_ADMIN_EMAIL")
    password = os.getenv("SERVICIOS_ADMIN_PASSWORD")

    log_step("Opening Admin login page")
    driver.get("https://staging-admin.coyoacan.io/auth/login")

    login_page = LoginPage(driver)

    log_step("Entering admin email")
    login_page.enter_email(email)

    log_step("Entering admin password")
    login_page.enter_password(password)

    log_step("Clicking Sign In")
    login_page.click_sign_in()

    WebDriverWait(driver, 10).until(
        EC.url_contains("/dashboard")
    )

    log_step("Dashboard URL detected", "PASS")

    dashboard_page = DashboardPage(driver)

    assert dashboard_page.is_dashboard_displayed()

    time.sleep(10)

    
    log_step("Dashboard validation passed", "PASS")