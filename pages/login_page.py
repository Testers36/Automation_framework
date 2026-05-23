from utils.waits import Waits
from selenium.webdriver.common.by import By

class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = Waits(driver)

    def enter_username(self, username):
        self.wait.wait_for_element(By.ID, "user-name").send_keys(username)

    def enter_password(self, password):
        self.wait.wait_for_element(By.ID, "password").send_keys(password)

    def click_login(self):
        self.wait.wait_for_element(By.ID, "login-button").click()