import selenium
from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get('https://www.daraz.com.bd/kitchen-fixtures/')

driver.maximize_window()

link = driver.find_element(By.XPATH, '//*[@id="root"]/div/div[2]/div[1]/div/div[1]/div[2]/div[2]/div/div/div[2]/div[2]/a').get_attribute('href')

print(link)

driver.get(link)
driver.maximize_window()

time.sleep(5)