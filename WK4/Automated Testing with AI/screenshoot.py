# Task 2: Automated Login Test using Selenium WebDriver
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# --- Setup ---
driver = webdriver.Chrome()  # Make sure ChromeDriver is installed
driver.get("https://the-internet.herokuapp.com/login")  # Demo login page

# Explicit wait
wait = WebDriverWait(driver, 10)

# --- Test Case 1: Valid Credentials ---
username_input = wait.until(EC.presence_of_element_located((By.ID, "username")))
username_input.send_keys("tomsmith")

password_input = driver.find_element(By.ID, "password")
password_input.send_keys("SuperSecretPassword!")

login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
login_button.click()

# Wait for success message
success_message = wait.until(EC.presence_of_element_located((By.ID, "flash"))).text
print("Valid Login Message:", success_message)

# --- Test Case 2: Invalid Credentials ---
username_input = wait.until(EC.presence_of_element_located((By.ID, "username")))
username_input.clear()
username_input.send_keys("tomsmith")

password_input = driver.find_element(By.ID, "password")
password_input.clear()
password_input.send_keys("wrong_password")

login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
login_button.click()

# Wait for error message
error_message = wait.until(EC.presence_of_element_located((By.ID, "flash"))).text
print("Invalid Login Message:", error_message)

# --- Take Screenshot ---
driver.save_screenshot("login_test_result.png")
print("Screenshot saved as login_test_result.png")

# --- Pause to view browser ---
time.sleep(5)

# --- Cleanup ---
driver.quit()
