import pytest
from selenium import webdriver
from src.product_page import ProductPage

def test_add_to_cart_flow():
    # Setup driver
    driver = webdriver.Chrome()
    driver.get("https://stepup-at24.onrender.com/products?category=Womens")
    
    # Initialize Page Object
    product_page = ProductPage(driver)
    
    # Act: Perform the add to cart action
    product_page.click_add_to_cart()
    
    driver.quit()