from utils.waits import Waits
from selenium.webdriver.common.by import By

class CartPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = Waits(driver)

    def is_product_present(self):
        return self.wait.wait_for_element(By.CLASS_NAME, "inventory_item_name").is_displayed()

    def click_checkout(self):
        self.wait.wait_for_element(By.ID, "checkout").click()