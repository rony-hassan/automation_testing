from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Launch browser
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service) 

driver.maximize_window()

print(driver.title)
driver.get("https://www.saucedemo.com/")

#login
user_name = driver.find_element(By.ID, "user-name" )
password = driver.find_element(By.ID,"password" )
login_button = driver.find_element(By.ID,"login-button" )

user_name.send_keys("standard_user")
password.send_keys("secret_sauce")
login_button.click()

# add a items to cart
inventory_image = driver.find_element(By.CLASS_NAME,'inventory_item_img')
inventory_image.click()

add_to_carts = driver.find_element(By.NAME,'add-to-cart')
add_to_carts.click()

# checking cart
shopping_cart = driver.find_element(By.CLASS_NAME,'shopping_cart_link')
shopping_cart.click()

print(driver.title)
driver.quit()