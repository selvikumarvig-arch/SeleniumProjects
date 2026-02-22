from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProductPage:
    def __init__(self, driver):
        self.driver = driver
        # Define locators as class variables
        self.ADD_TO_CART_BUTTON = (By.CLASS_NAME, "cart")
        self.CART_COUNT = (By.CLASS_NAME, "bi-cart")

    def click_add_to_cart(self):

        """Clicks the add to cart button using an explicit wait."""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.ADD_TO_CART_BUTTON)
        ).click()

 