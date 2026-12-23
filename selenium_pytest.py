import time
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.common.by import By
import openpyxl


wookbook=openpyxl.load_workbook("excelsheet.xlsx")
login_sheet=wookbook["Login"]
customer_sheet=wookbook["customer_details"]

test_data=[]
login_data = []
customer_data=[]
for row in range(2,login_sheet.max_row+1):
    username=login_sheet.cell(row,1).value
    password=login_sheet.cell(row,2).value

    firstname=customer_sheet.cell(row,1).value
    lastname=customer_sheet.cell(row,2).value
    postalcode=customer_sheet.cell(row,3).value

    login_data.append((username,password))
    customer_data.append((firstname,lastname,postalcode))



class Selenium1:

    def __init__(self, driver):
        self.driver = driver
        

    def login(self,u_n,ps):
        self.driver.find_element(By.ID,"user-name").send_keys(u_n)
    # wait.until(EC.presence_of_element_located((By.ID,"user-name"))).send_keys("standard_user")
        time.sleep(2)
        self.driver.find_element(By.ID,"password").send_keys(ps)
        time.sleep(2)
        print("Login Successfull...")

        self.driver.find_element(By.NAME,"login-button").click()
        # wait.until(EC.presence_of_element_located((By.NAME,"login-button"))).click()
        time.sleep(2)
        #self.driver.quit()
    def add_to_card(self):
        self.driver.implicitly_wait(10)
        self.driver.find_element(By.ID,"add-to-cart-sauce-labs-backpack").click()
        time.sleep(2)
        self.driver.find_element(By.XPATH,'//*[@id="shopping_cart_container"]/a').click()
        time.sleep(2)
    def open_card(self):
        self.driver.find_element(By.NAME,'checkout').click()
        time.sleep(2)
    def customer_details(self,f_n,l_n,z_c):
        self.driver.find_element(By.ID,"first-name").send_keys(f_n)
        time.sleep(2)
        self.driver.find_element(By.ID,"last-name").send_keys(l_n)
        time.sleep(2)
        self.driver.find_element(By.ID,"postal-code").send_keys(z_c)
        time.sleep(2)
        self.driver.find_element(By.ID,"continue").click()
        time.sleep(2)
    def finish(self):
        self.driver.find_element(By.NAME,"finish").click()
        time.sleep(2)
    def back_to_home(self):
        self.driver.find_element(By.NAME,"back-to-products").click()

    
@pytest.mark.parametrize("i",range(len(login_data)))
def test_login(i):
    try:
        driver=webdriver.Chrome()
        driver.get("https://www.saucedemo.com/")
        driver.maximize_window()
        obj=Selenium1(driver)
        obj.login(login_data[i][0], login_data[i][1])
        obj.add_to_card()
        obj.open_card()
        obj.customer_details(customer_data[i][0], customer_data[i][1], customer_data[i][2])
        obj.finish()
        obj.back_to_home()

    # except Exception as e:
    #     print(e)
    finally:
        driver.quit()
            