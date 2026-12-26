import re
from playwright.sync_api import expect
from pages.login_page import LoginPage

# 1. Valid Login (Positive Test)
def test_valid_login(page):
    login_pg = LoginPage(page)
    login_pg.open_url()
    login_pg.login("standard_user", "secret_sauce")
    expect(page).to_have_url(re.compile(".*inventory.html"))

# 2. Invalid Password (Negative Test)
def test_invalid_password(page):
    login_pg = LoginPage(page)
    login_pg.open_url()
    login_pg.login("standard_user", "galat_password")
    expect(login_pg.error_message).to_contain_text("Username and password do not match")

# 3. Invalid Username (Negative Test)
def test_invalid_username(page):
    login_pg = LoginPage(page)
    login_pg.open_url()
    login_pg.login("galat_user", "secret_sauce")
    expect(login_pg.error_message).to_contain_text("Username and password do not match")

# 4. Empty Username (Blank Field Validation)
def test_empty_username(page):
    login_pg = LoginPage(page)
    login_pg.open_url()
    login_pg.login("", "secret_sauce")
    expect(login_pg.error_message).to_contain_text("Username is required")

# 5. Empty Password (Blank Field Validation)
def test_empty_password(page):
    login_pg = LoginPage(page)
    login_pg.open_url()
    login_pg.login("standard_user", "")
    expect(login_pg.error_message).to_contain_text("Password is required")

# 6. Locked Out User (Special Edge Case)
def test_locked_out_user(page):
    login_pg = LoginPage(page)
    login_pg.open_url()
    login_pg.login("locked_out_user", "secret_sauce")
    expect(login_pg.error_message).to_contain_text("Sorry, this user has been locked out")




