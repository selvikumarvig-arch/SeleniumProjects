from selenium import webdriver
from src.logout_page import Logout

def test_logout():
    driver = webdriver.Chrome()
    driver.get("https://stepup-at24.onrender.com")
    logout_page = Logout(driver)

    #Logout
    logout_page.click_logout()
    assert logout_page.is_logout_successful(), "Logout failed!"
    
    driver.quit()















