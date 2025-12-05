from selenium import webdriver
import time

# 1. Open Chrome Browser
driver = webdriver.Chrome()

# 2. Navigate to Google
driver.get("https://www.google.com")

# 3. Print the title of the page to the terminal (Proof it works)
print("I have opened: " + driver.title)

# 4. Wait for 5 seconds so you can see it
time.sleep(5)

# 5. Close the browser
driver.quit()