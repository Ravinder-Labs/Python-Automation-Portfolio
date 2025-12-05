from selenium import webdriver
import pytest

# --- PART 1: THE BUTLER (FIXTURE) ---
# Ye function khud run nahi hota, ye dusro ki madad karta hai
@pytest.fixture()
def driver_setup():
    print("\n--- 🟢 Butler: Ji Malik, Browser khol raha hoon ---")
    driver = webdriver.Chrome()
    driver.maximize_window()
    
    # YIELD ka matlab: "Ab jao Test chalao, main yahin rukta hoon"
    yield driver 
    
    # Jab Test khatam ho jayega, code wapas yahan aayega
    print("\n--- 🔴 Butler: Kaam khatam, Browser band kar raha hoon ---")
    driver.quit()

# --- PART 2: THE TEST (LOGIC ONLY) ---
# Notice kar: Bracket mein humne 'driver_setup' pass kiya hai (Naukar ko bulaya)
@pytest.mark.parametrize("url, keyword", [
    ("https://www.google.com", "Google"),
    ("https://www.facebook.com", "Facebook"),
    ("https://www.flipkart.com", "Shopping")
])
def test_multiple_sites(driver_setup, url, keyword):
    driver = driver_setup # Naukar se browser manga
    
    print(f"Testing URL: {url}")
    driver.get(url)
    
    actual_title = driver.title
    
    # Assert kar rahe hain ki keyword title mein hai ya nahi
    assert keyword in actual_title