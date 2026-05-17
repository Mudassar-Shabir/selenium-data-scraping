# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# import time

# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# # 1. Open site
# driver.get("https://www.saucedemo.com/")

# # 2. Enter username
# driver.find_element(By.ID, "user-name").send_keys("standard_user")

# # 3. Enter password
# driver.find_element(By.ID, "password").send_keys("secret_sauce")

# # 4. Click login
# driver.find_element(By.ID, "login-button").click()

# time.sleep(5)

# # 5. Verify login success
# if "inventory" in driver.current_url:
#     print("TEST PASSED: Login successful")
# else:
#     print("TEST FAILED")

# driver.quit()
# for i in range(5):
#     print(i)
# student = {
#     "name": "Ali",
#     "age": 20,
#     "city": "Sargodha"
# }
# print(student["age"])
import csv
import requests

data = requests.get("https://jsonplaceholder.typicode.com/users").json()

with open("users.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Email"])

    for user in data:
        writer.writerow([user["name"], user["email"]])