from components.locators import logo, username, password
from pages.swag_labs import SwagLabs

def test_check_icon(browser):
    swag_labs_page = SwagLabs(browser)
    swag_labs_page.visit()
    swag_labs_page.exist_element(logo)

def test_check_username(browser):
    swag_labs_page = SwagLabs(browser)
    swag_labs_page.visit()
    swag_labs_page.exist_element(username)

def test_check_password(browser):
    swag_labs_page = SwagLabs(browser)
    swag_labs_page.visit()
    swag_labs_page.exist_element(password)