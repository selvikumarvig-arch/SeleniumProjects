from selenium.webdriver.common.by import By
from selenium import webdriver
import time
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Logout:

    def click_logout(self):
        self.logout_link = (By.XPATH, "//a[@href='hhttps://stepup-at24.onrender.com/' and text()='Logout']")
        
        dropdown_button = WebDriverWait(self.driver, 20).until(
        EC.element_to_be_clickable((By.ID, "userProfileDropdown"))
    )
        dropdown_button.click()

        logout_link = WebDriverWait(self.driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Logout')]"))
    )
        time.sleep(20)
        self.driver.find_element(*self.logout_link).click()

    def is_logout_successful(self):
        # Returns True if login button is displayed after logout
        return self.driver.find_element(*self.login_button).is_displayed()