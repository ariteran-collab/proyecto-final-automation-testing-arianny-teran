from selenium.webdriver.common.by import By
 
 
class CheckoutPage:
 
    FIRST_NAME = (
    By.ID,
    "first-name"
    )
 
    LAST_NAME = (
    By.ID,
    "last-name"
    )
 
    POSTAL = (
    By.ID,
    "postal-code"
    )
 
    CONTINUE = (
    By.ID,
    "continue"
    )
 
    FINISH = (
    By.ID,
    "finish"
    )
 
    CONFIRMATION = (
    By.CLASS_NAME,
    "complete-header"
    )
 
def __init__(self, driver):
    self.driver = driver
 
def complete_checkout(
    self,
    first_name,
    last_name,
    postal
    ):
 
    self.driver.find_element(
        *self.FIRST_NAME
    ).send_keys(first_name)
 
    self.driver.find_element(
        *self.LAST_NAME
    ).send_keys(last_name)
 
    self.driver.find_element(
        *self.POSTAL
    ).send_keys(postal)
 
    self.driver.find_element(
        *self.CONTINUE
    ).click()
 
    self.driver.find_element(
    *self.FINISH
    ).click()
 
def confirmation(self):
 
    return self.driver.find_element(
        *self.CONFIRMATION
    ).text