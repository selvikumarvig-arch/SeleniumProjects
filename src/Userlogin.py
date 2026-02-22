from selenium.webdriver.common.by import By
from selenium import webdriver
import time
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.name_field = (By.NAME, "email")
        self.password = (By.NAME, "password")
        self.login_button = (By.XPATH, "//button[text()='Log In']")
    
    def login(self, username,password):
        self.driver.find_element(*self.name_field).send_keys(username)
        #self.driver.find_element(*self.email_field).send_keys(email)
        self.driver.find_element(*self.password).send_keys(password)

        time.sleep(20)
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        self.driver.find_element(*self.login_button).click()

  