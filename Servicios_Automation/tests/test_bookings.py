from pages.login_page import LoginPage
from pages.bookings_page import BookingsPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from dotenv import load_dotenv
from utils.logger import log_step
import os
import time

load_dotenv()


def test_bookings_page(driver):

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

    log_step("Admin Dashboard loaded", "PASS")

    bookings_page = BookingsPage(driver)

    log_step("Opening Bookings")
    bookings_page.click_bookings()

    log_step("Verifying Bookings Management page")
    assert bookings_page.is_bookings_page_displayed()

    log_step("Waiting for booking data to load")
    bookings_page.wait_for_bookings_to_load()

    time.sleep(10)

    log_step("Booking data loaded successfully", "PASS")