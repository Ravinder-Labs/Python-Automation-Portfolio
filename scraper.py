from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

# 1. Login (Fast forward)
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()
time.sleep(3) 

# --- YAHAN SE NAYA KAAM SHURU ---

# Hume "Sauce Labs Backpack" ka naam chahiye.
# Maine Inspect kiya, uska ID hai: "item_4_title_link"
# Par hume Link nahi, uska TEXT chahiye.

product_name = driver.find_element(By.ID, "item_4_title_link").text
print("Product mila: " + product_name)

# ... (Upar ka code wahi rahega)

# 1. Product Name nikala
product_name = driver.find_element(By.ID, "item_4_title_link").text
print("Product Name: " + product_name)

# 2. Price nikala (Tera wala Class Name use karke)
price = driver.find_element(By.CLASS_NAME, "inventory_item_price").text
print("Price: " + price)

# 3. Safayi se band karo
driver.quit()

# AB TERA KAAM (Challenge):
# 1. Website pe "Inspect" kar aur Backpack ke PRICE ka locator dhoond.
#    (Hint: Ye ID nahi hoga, 'Class Name' ho sakta hai).
# 2. Uska text nikal aur print kar.

# driver.quit()  <-- Abhi mat band kar, taaki tu inspect kar sake.