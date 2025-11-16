from selenium import webdriver
import time
from selenium.webdriver.common.by import By
import math

driver = webdriver.Chrome() #Client library 
driver.get('https://www.daraz.com.bd/manual-juicers/')
driver.maximize_window()

text = driver.find_element(By.XPATH, '//*[@id="root"]/div/div[2]/div[1]/div/div[1]/div[1]/div/div[1]/div/div/span[1]').text
number = int(text.split(' ')[0])
iteration = math.ceil(number/40)

text_list = []
for i in range (1, iteration+1):
    driver.get(f'https://www.daraz.com.bd/manual-juicers/?page={i}')
    time.sleep(1)
    items = driver.find_elements(By.XPATH, '//*[@id="root"]/div/div[2]/div[1]/div/div[1]/div[2]/div')
    count=len(items)
    print(f'Number of items in page {i}: {count}')
    
    for j in range (1, count+1):
        text_item = driver.find_element(By.XPATH, '//*[@id="root"]/div/div[2]/div[1]/div/div[1]/div[2]/div['+str(j)+']/div/div/div[2]/div[2]/a').text
        text_list.append(text_item)

print(text_list)
time.sleep(5)  
