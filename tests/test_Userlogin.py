from selenium import webdriver
from src.Userlogin import LoginPage

def test_login_logout():
    driver = webdriver.Chrome()
    driver.get("https://stepup-at24.onrender.com/login")
    login_page = LoginPage(driver)

    # Login
    login_page.login("1234567890", "Stepup@123")
    assert login_page.click_logout(),"Login Failed - No Logout found"
    
    driver.quit()