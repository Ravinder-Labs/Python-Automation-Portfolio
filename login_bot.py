from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 1. Driver ko bulao (Titu Mama ka Driver)
driver = webdriver.Chrome()

# 2. Website pe jao
driver.get("https://www.saucedemo.com/")
time.sleep(2)

print("--- Jasoosi Shuru ---")

# 3. Username daalo (Yeh maine kar diya tere liye)
driver.find_element(By.ID, "user-name").send_keys("standard_user")
print("Username daal diya...")

# 4. Password daalo (YOUR TURN)
# Chrome mein Inspect kar ke Password ka ID dhoond aur niche replace kar
driver.find_element(By.ID, "password").send_keys("secret_sauce")
print("Password bhi daal diya...")

# 5. Login Button dabao (YOUR TURN)
# Chrome mein Button ka ID dhoond aur niche replace kar
driver.find_element(By.ID, "login-button").click()
print("Button daba diya! Andar ghus gaye!")
# --- NEW VERIFICATION LOGIC ---
time.sleep(3) # Page load hone ka wait karo

actual_url = driver.current_url  # Robot, batao abhi hum kahan hain?

if "inventory" in actual_url:
    print("✅ TEST PASSED: Hum andar hain! URL sahi hai.")
else:
    print("❌ TEST FAILED: Login nahi hua. Abhi bhi hum yahan hain: " + actual_url)

# 6. Thoda wait karo taaki hum dekh sake
time.sleep(5)
driver.quit()