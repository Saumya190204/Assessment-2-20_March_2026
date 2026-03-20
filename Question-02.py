from time import sleep
from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
o=ChromeOptions()
o.add_experimental_option("detach",True)
driver=Chrome(options=o)
driver.implicitly_wait(10)
driver.get("https://www.saucedemo.com/")
driver.maximize_window()
wait=WebDriverWait(driver,10)
username=wait.until(EC.visibility_of_element_located((By.ID,'user-name')))
username.send_keys("standard_user")
password=wait.until(EC.visibility_of_element_located((By.ID,'password')))
password.send_keys("secret_sauce")
btn=wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@id='login-button']")))
btn.click()
sleep(5)
title=wait.until(EC.visibility_of_element_located((By.XPATH,"//span[@class='title']")))
print("The title is :",title.text)
name=driver.find_elements(By.CLASS_NAME,"inventory_item_name ")
for i in range(len(name)):
    print(name[i].text)
price=driver.find_elements(By.XPATH,"//div[@class='inventory_item_price']")
for i in range(len(price)):
    print(price[i].text)
driver.find_element(By.ID,"add-to-cart-sauce-labs-fleece-jacket").click()
driver.close()