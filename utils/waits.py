from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Waits:

    def __init__(self, driver):
        self.driver = driver

    def wait_for_element(self, locator_type, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((locator_type, locator))
        )