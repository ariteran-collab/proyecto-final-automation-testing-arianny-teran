from selenium.webdriver.common.by import By
 
 
class CartPage:
 
    CHECKOUT = (
    By.ID,
    "checkout"
    )
 
    REMOVE = (
    By.ID,
    "remove-sauce-labs-backpack"
    )
 
def __init__(self, driver):
    self.driver = driver
 
def checkout(self):
 
    self.driver.find_element(
        *self.CHECKOUT
    ).click()
 
def remove_product(self):
 
    self.driver.find_element(
    *self.REMOVE
    ).click()