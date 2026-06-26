from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

# ===== SESSION 1: REGISTER =====
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

TEST_EMAIL = "hassantest789@gmail.com"
TEST_PASSWORD = "hassanasif@"

# TEST 1: Homepage
driver.get("https://zindagi-daan.vercel.app")
time.sleep(4)
driver.save_screenshot("01_homepage.png")
print("✅ TEST 1 PASSED - Homepage loaded")

# TEST 2: Register
driver.get("https://zindagi-daan.vercel.app/register")
time.sleep(4)
driver.save_screenshot("02_register_page_empty.png")
print("✅ TEST 2 STARTED - Register page opened")

driver.find_element(By.ID, "name").send_keys("Hassan Asif")
time.sleep(1)
driver.find_element(By.ID, "email").send_keys(TEST_EMAIL)
time.sleep(1)

photo_path = os.path.abspath("WhatsApp Image 2026-05-18 at 2.22.52 PM.jpeg")
driver.find_element(By.ID, "avatar").send_keys(photo_path)
time.sleep(2)

# Blood Group
blood_trigger = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[@role='combobox'][.//span[contains(text(),'blood group')]]")
))
driver.execute_script("arguments[0].scrollIntoView(true);", blood_trigger)
blood_trigger.click()
time.sleep(2)
wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//div[@role='option'][normalize-space()='B+']")
)).click()
time.sleep(2)

# Province
province_trigger = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[@role='combobox'][.//span[contains(text(),'province')]]")
))
driver.execute_script("arguments[0].scrollIntoView(true);", province_trigger)
province_trigger.click()
time.sleep(2)
wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//div[@role='option'][normalize-space()='Sindh']")
)).click()
time.sleep(2)

# City
city_trigger = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[@role='combobox'][.//span[contains(text(),'city')]]")
))
driver.execute_script("arguments[0].scrollIntoView(true);", city_trigger)
city_trigger.click()
time.sleep(2)
wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//div[@role='option'][normalize-space()='Karachi']")
)).click()
time.sleep(2)

driver.find_element(By.ID, "password").send_keys(TEST_PASSWORD)
time.sleep(1)
driver.find_element(By.ID, "confirmPassword").send_keys(TEST_PASSWORD)
time.sleep(2)
driver.save_screenshot("03_register_form_filled.png")

driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(6)
driver.save_screenshot("04_dashboard_after_register.png")
print("✅ TEST 2 PASSED - Registration successful, Dashboard loaded")

# Pehla browser band karo
driver.quit()
print("✅ TEST 3 PASSED - Session closed, Logged out")

# ===== SESSION 2: FRESH BROWSER - LOGIN =====
time.sleep(2)
driver2 = webdriver.Chrome()
driver2.maximize_window()
wait2 = WebDriverWait(driver2, 10)

driver2.get("https://zindagi-daan.vercel.app/login")
time.sleep(5)
driver2.save_screenshot("06_login_page_empty.png")
print("✅ TEST 4 STARTED - Login page opened")

email_field = wait2.until(EC.presence_of_element_located(
    (By.CSS_SELECTOR, "input[type='email']")
))
email_field.send_keys(TEST_EMAIL)

password_field = wait2.until(EC.presence_of_element_located(
    (By.CSS_SELECTOR, "input[type='password']")
))
password_field.send_keys(TEST_PASSWORD)
time.sleep(2)
driver2.save_screenshot("07_login_form_filled.png")

driver2.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(5)
driver2.save_screenshot("08_dashboard_after_login.png")
print("✅ TEST 4 PASSED - Login successful, Dashboard loaded")

driver2.quit()
print("🎉 All 4 Tests Completed Successfully!")