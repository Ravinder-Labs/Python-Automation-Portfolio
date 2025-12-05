from selenium import webdriver
driver = webdriver.Chrome()
driver.get("https://www.google.com")
page_title = driver.title
assert "google" in page_title.lower()
print(f"Badhai ho {page_title} is correct")
driver.quit()