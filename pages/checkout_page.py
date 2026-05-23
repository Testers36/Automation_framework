from selenium.webdriver.common.by import By


from utils.waits import Waits
from selenium.webdriver.common.by import By

# class CheckoutPage:
#
#     def __init__(self, driver):
#         self.driver = driver
#         self.wait = Waits(driver)
#
#     def enter_details(self, fname, lname, zip):
#         self.wait.wait_for_element(By.ID, "first-name").send_keys(fname)
#         self.wait.wait_for_element(By.ID, "last-name").send_keys(lname)
#         self.wait.wait_for_element(By.ID, "postal-code").send_keys(zip)


"""
CheckoutPage page object.

Contains helpers to interact with the checkout steps of the Sauce Demo flow:
- enter_details: fills first name, last name and postal code on the "Checkout: Your Information" page
- click_continue: moves from the information page to the overview page
- click_finish: completes the order from the overview page
- get_confirmation_header / get_confirmation_text: read the final success message on the completion page

Usage example:
    checkout = CheckoutPage(driver)
    checkout.enter_details("Abhi", "Gaur", "110034")
    checkout.click_continue()
    checkout.click_finish()
    assert checkout.get_confirmation_header() == "Thank you for your order!"
"""

from typing import Optional
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from utils.waits import Waits


class CheckoutPage:
    """
    Page object for checkout-related pages (information, overview, complete).

    This class uses the `Waits` helper to wait for elements to be visible before interacting.
    The methods are small and focused so tests can be expressive and robust.
    """

    # Locators used across the checkout pages. Keeping them here centralizes selector maintenance.
    FIRST_NAME_ID = "first-name"
    LAST_NAME_ID = "last-name"
    POSTAL_CODE_ID = "postal-code"
    CONTINUE_ID = "continue"
    FINISH_ID = "finish"
    COMPLETE_HEADER_CLASS = "complete-header"
    COMPLETE_TEXT_CLASS = "complete-text"

    def __init__(self, driver: WebDriver):
        """
        Initialize the CheckoutPage.

        Args:
            driver: Selenium WebDriver instance already pointing to the site.
        """
        self.driver: WebDriver = driver
        self.wait = Waits(driver)

    def enter_details(self, fname: str, lname: str, zip_code: str) -> None:
        """
        Enter checkout details on the "Checkout: Your Information" page.

        This method waits for each input to be visible before sending keys, which helps
        avoid flaky tests when the page takes a moment to render.

        Args:
            fname: First name to enter.
            lname: Last name to enter.
            zip_code: Postal / ZIP code to enter.
        """
        # Wait for the first name input and enter text
        self.wait.wait_for_element(By.ID, self.FIRST_NAME_ID).send_keys(fname)

        # Wait for the last name input and enter text
        self.wait.wait_for_element(By.ID, self.LAST_NAME_ID).send_keys(lname)

        # Wait for the postal code input and enter text
        self.wait.wait_for_element(By.ID, self.POSTAL_CODE_ID).send_keys(zip_code)

    def click_continue(self) -> None:
        """
        Click the Continue button on the information page to go to the overview page.

        Waits for the button to be visible before clicking to reduce flakiness.
        """
        self.wait.wait_for_element(By.ID, self.CONTINUE_ID).click()

    def click_finish(self) -> None:
        """
        Click the Finish button on the overview page to complete the order.

        After clicking, the site navigates to the order complete page where confirmation
        header and text can be read with `get_confirmation_header` and `get_confirmation_text`.
        """
        self.wait.wait_for_element(By.ID, self.FINISH_ID).click()

    def get_confirmation_header(self) -> Optional[str]:
        """
        Return the confirmation header text on the order complete page.

        Returns:
            The header string if present, otherwise None.
        """
        try:
            return self.wait.wait_for_element(By.CLASS_NAME, self.COMPLETE_HEADER_CLASS).text
        except Exception:
            return None

    def get_confirmation_text(self) -> Optional[str]:
        """
        Return the confirmation body text on the order complete page.

        Returns:
            The confirmation paragraph text if present, otherwise None.
        """
        try:
            return self.wait.wait_for_element(By.CLASS_NAME, self.COMPLETE_TEXT_CLASS).text
        except Exception:
            return None

    @property
    def current_url(self) -> str:
        """Return the current browser URL (convenience wrapper)."""
        return self.driver.current_url