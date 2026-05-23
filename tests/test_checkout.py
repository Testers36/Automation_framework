# from selenium.webdriver.common.by import By
#
# from pages.login_page import LoginPage
# from pages.product_page import ProductPage
# from pages.cart_page import CartPage
# from pages.checkout_page import CheckoutPage
#
# def test_complete_flow(driver):
#
#     # Login
#     login = LoginPage(driver)
#     login.enter_username("standard_user")
#     login.enter_password("secret_sauce")
#     login.click_login()
#
#     # Add to cart
#     product = ProductPage(driver)
#     product.add_to_cart()
#     product.go_to_cart()
#
#     # Cart
#     cart = CartPage(driver)
#     assert cart.is_product_present()
#
#     # MUST CLICK CHECKOUT FIRST
#     cart.click_checkout()
#
#     # Checkout
#     cart.driver.find_element(By.ID, "checkout").click()
#
#     print(driver.current_url)
#
#     checkout = CheckoutPage(driver)
#     checkout.enter_details("Abhi", "Gaur", "110034")
#
#     assert "checkout-complete" in driver.current_url

from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def test_checkout_complete_message(driver):
        # Login
        login = LoginPage(driver)
        login.enter_username("standard_user")
        login.enter_password("secret_sauce")
        login.click_login()

        # Add to cart
        product = ProductPage(driver)
        product.add_to_cart()
        product.go_to_cart()

        # Cart
        cart = CartPage(driver)
        assert cart.is_product_present()

        # Go to Checkout
        cart.click_checkout()

        # Fill checkout info
        checkout = CheckoutPage(driver)
        checkout.enter_details("Abhi", "Gaur", "110034")

        # Click Continue (to overview) then Finish (to complete)
        # Using the Waits instance attached to the page object for robustness
        checkout.wait.wait_for_element(By.ID, "continue").click()
        checkout.wait.wait_for_element(By.ID, "finish").click()

        # Assert confirmation header and text
        header = checkout.wait.wait_for_element(By.CLASS_NAME, "complete-header").text
        body = checkout.wait.wait_for_element(By.CLASS_NAME, "complete-text").text

        assert header == "Thank you for your order!"
        assert body == "Your order has been dispatched, and will arrive just as fast as the pony can get there!"