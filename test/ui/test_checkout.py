from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
 
 
def test_complete_checkout(driver):
 
    LoginPage(driver).open()
 
    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )
 
    inventory = InventoryPage(driver)
 
    inventory.add_product()
 
    inventory.open_cart()
 
    cart = CartPage(driver)
 
    cart.checkout()
 
    checkout = CheckoutPage(driver)
 
    checkout.complete_checkout(
        "Arianny",
        "Teran",
        "1000"
    )
 
    assert (
        checkout.confirmation()
        == "Thank you for your order!"
    )