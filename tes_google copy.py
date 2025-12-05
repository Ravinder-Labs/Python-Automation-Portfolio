from selenium import webdriver
import pytest

from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.flipkart.com")

print("---jassoosi report-----")

print("Title ye hai :- " + driver.title)
print("URL ye hai :- " + driver.current_url)

driver.quit()

