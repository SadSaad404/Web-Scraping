from selenium import webdriver
import time
from selenium.webdriver.common.by import By
import requests
import os
driver = webdriver.Chrome()

driver.get('https://www.daraz.com.bd/kitchen-fixtures/')
driver.maximize_window()

image = driver.find_element(By.XPATH, '//*[@id="root"]/div/div[2]/div[1]/div/div[1]/div[2]/div[1]/div/div/div[1]/div/a/div/img').get_attribute('src')

download_image = requests.get(image)

with open(os.path.join(r'C:\Users\nothi\Desktop\NLP-08\Web Scrapping', 'downloaded_image.jpg'), 'wb') as file:
    file.write(download_image.content)

time.sleep(5)