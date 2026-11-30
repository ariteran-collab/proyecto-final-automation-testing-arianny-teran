from pages.login_page import LoginPage
import pandas as pd
import pytest
 
 
def test_login_success(driver):
 
    page = LoginPage(driver)
 
    page.open()
 
    page.login(
        "standard_user",
        "secret_sauce"
    )
 
    assert "inventory" in driver.current_url
 
 
data = pd.read_csv(
    "data/login_data.csv"
    )
 
 
@pytest.mark.parametrize(
    "username,password",
    data.values
    )
def test_login_invalid(
    driver,
    username,
    password
):
 
    page = LoginPage(driver)
 
    page.open()
 
    page.login(
        username,
        password
    )
 
    assert (
        "Epic sadface"
        in page.get_error_message()
    )
