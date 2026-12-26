from playwright.sync_api import expect
from pages.login_page import LoginPage

def test_valid_login(page):
    login_pg = LoginPage(page)
    
    # 1. Open Website 
    login_pg.open_url()
    
    # 2. login Valid username aur password   
    login_pg.login("standard_user", "secret_sauce")
    
    # 3. Check after login inventory page open or not
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    



