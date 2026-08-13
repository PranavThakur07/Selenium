from selenium.webdriver.common.by import By


class DashboardPage:

    DASHBOARD_TEXT = (By.XPATH, "//span[normalize-space()='Dashboard']")

    def __init__(self, driver):
        self.driver = driver

    def is_dashboard_displayed(self):
        return self.driver.find_element(*self.DASHBOARD_TEXT).is_displayed()