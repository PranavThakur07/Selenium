import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-notifications")

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()

    driver.execute_cdp_cmd(
        "Network.setCacheDisabled",
        {"cacheDisabled": True}
    )

    yield driver

    driver.quit()