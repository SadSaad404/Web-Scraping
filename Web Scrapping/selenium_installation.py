from selenium import webdriver
import time

driver = webdriver.Chrome() #Client library

driver.get('http://google.com')

time.sleep(5)
