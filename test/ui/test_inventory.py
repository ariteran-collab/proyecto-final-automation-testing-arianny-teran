from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
 
 
def test_add_product(driver):
 
    LoginPage(driver).open()
 
    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )
 
    inventory = InventoryPage(driver)
 
    inventory.add_product()
 
    assert (
    inventory.cart_count() == "1"
    )