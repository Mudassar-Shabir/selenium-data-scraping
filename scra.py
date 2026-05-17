from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import csv

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://priceoye.pk/")

time.sleep(7)

products = driver.find_elements(By.CLASS_NAME, "productBox")
with open("products.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Price"])

    print("Total Products:", len(products))

    for product in products:

      try:
         title = product.find_element(By.CLASS_NAME, "p-title").text

         price = product.find_element(By.CLASS_NAME, "price-box").text
        
         if not title or not price:
                continue
         writer.writerow([title, price])
        # print(title)
        # print(price)
        # print("-----")

      except Exception as e:
        print("Error:", e)

driver.quit()
print("Data has been saved to products.csv")