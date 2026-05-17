from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://lms.digiskills.pk/")

wait = WebDriverWait(driver, 10)

username = wait.until(EC.presence_of_element_located((By.ID, "txtStudentId")))
username.send_keys("shabirmudassar136@gmail.com")

password = wait.until(EC.presence_of_element_located((By.ID, "txtNewPassword")))
password.send_keys("DigiSkills#0302")

driver.find_element(By.ID, "btnLogin").click()

wait.until(EC.url_contains("inventory"))

print("LOGIN TEST PASSED")

driver.quit()