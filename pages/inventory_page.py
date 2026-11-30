from selenium.webdriver.common.by import By
 
 
class InventoryPage:
 
    ADD_BACKPACK = (
        By.ID,
        "add-to-cart-sauce-labs-backpack"
    )
 
    CART = (
        By.CLASS_NAME,
        "shopping_cart_link"
    )
 
    BADGE = (
        By.CLASS_NAME,
        "shopping_cart_badge"
    )
 
def __init__(self, driver):
    self.driver = driver
 
def add_product(self):
 
    self.driver.find_element(
    *self.ADD_BACKPACK
    ).click()
 
def open_cart(self):
 
    self.driver.find_element(
        *self.CART
    ).click()
 
def cart_count(self):
 
    return self.driver.find_element(
        *self.BADGE
    ).text