import csv
from selenium import webdriver
from selenium .webdriver.common.by import By
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.saucedemo.com/")
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()
print("Price list nikal raha hun")
all_prices= driver.find_elements(By.CLASS_NAME, "inventory_item_price")
print("file bnani shuru")
file= open("prcies.csv","w", newline="" )
writer =csv.writer(file)
writer.writerow(["Price List"])
for price in all_prices:
    txt = price.text
    print(f"writing: {txt}")
    writer.writerow([txt])
file.close()
print("!-------kaam khtam! prices.csv check kro------")
# print(f"total product mile",{len(all_prices)})
# for price in all_prices:
#     print(price.text)


driver.quit()