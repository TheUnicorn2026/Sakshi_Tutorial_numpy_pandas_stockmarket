from selenium import webdriver
from selenium.webdriver.common.by import By 
import time

driver = webdriver.Chrome()

driver.get("https://hscresult.mkcl.org/")

time.sleep(3) #wait for page to load 

headings = driver.find_elements(By.TAG_NAME,"h2")
for h in headings:
    print(h.text)

driver.quit()
