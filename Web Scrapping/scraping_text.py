from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver = webdriver.Chrome() #Client library

driver.get('https://www.daraz.com.bd/kitchen-fixtures/')

driver.maximize_window()

text_list=[]

for i in range (1,3):
    j=str(i)
    text1= driver.find_element(By.XPATH, '//*[@id="root"]/div/div[2]/div[1]/div/div[1]/div[1]/div/div[1]/div/div/span['+j+']').text
    text_list.append(text1)

print(text_list)
time.sleep(5)