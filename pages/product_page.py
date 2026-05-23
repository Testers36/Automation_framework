from utils.waits import Waits
from selenium.webdriver.common.by import By

class ProductPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = Waits(driver)

    def add_to_cart(self):
        self.wait.wait_for_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    def go_to_cart(self):
        self.wait.wait_for_element(By.CLASS_NAME, "shopping_cart_link").click()