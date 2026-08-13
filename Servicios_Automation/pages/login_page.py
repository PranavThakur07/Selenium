from selenium.webdriver.common.by import By


class LoginPage:

    EMAIL = (By.NAME, "email")
    PASSWORD = (By.NAME, "password")
    SIGN_IN = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        self.driver = driver

    def enter_email(self, email):
        self.driver.find_element(*self.EMAIL).send_keys(email)

    def enter_password(self, password):
        self.driver.find_element(*self.PASSWORD).send_keys(password)

    def click_sign_in(self):
        self.driver.find_element(*self.SIGN_IN).click()