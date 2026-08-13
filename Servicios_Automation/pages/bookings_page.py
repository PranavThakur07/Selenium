from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BookingsPage:

    BOOKINGS_MENU = (By.XPATH, "//span[normalize-space()='Bookings']")
    BOOKINGS_HEADING = (
        By.XPATH,
        "//*[normalize-space()='Bookings Management']"
    )
    BOOKING_ROW = (By.CSS_SELECTOR, "table.w-full tbody tr")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 60)

    def click_bookings(self):
        bookings_menu = self.wait.until(
            EC.element_to_be_clickable(self.BOOKINGS_MENU)
        )
        bookings_menu.click()

    def is_bookings_page_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.BOOKINGS_HEADING)
        ).is_displayed()

    def wait_for_bookings_to_load(self):
        return self.wait.until(
            EC.presence_of_element_located(self.BOOKING_ROW)
        )