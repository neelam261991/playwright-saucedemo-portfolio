from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

def test_complete_end_to_end_checkout(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    checkout_page = CheckoutPage(page)

    # 1. Login aur Product Add karein
    page.goto("https://saucedemo.com")
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_product_by_index(0)
    inventory_page.open_cart()

    # 2. Checkout details bharein aur order finish karein
    checkout_page.start_checkout()
    checkout_page.fill_checkout_info("Neelam", "Kumari", "831001")
    checkout_page.finish_order()

    # 3. Order success message verify karein
    assert checkout_page.get_success_message() == "Thank you for your order!"

def test_checkout_with_missing_first_name(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    checkout_page = CheckoutPage(page)

    page.goto("https://saucedemo.com")
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_product_by_index(0)
    inventory_page.open_cart()

    # First Name khaali chhod dein
    checkout_page.start_checkout()
    checkout_page.fill_checkout_info("", "Kumari", "831001")

    assert "Error: First Name is required" in checkout_page.get_error_message()

def test_checkout_with_missing_postal_code(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    checkout_page = CheckoutPage(page)

    page.goto("https://saucedemo.com")
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_product_by_index(0)
    inventory_page.open_cart()

    # Postal Code khaali chhod dein
    checkout_page.start_checkout()
    checkout_page.fill_checkout_info("Neelam", "Kumari", "")

    assert "Error: Postal Code is required" in checkout_page.get_error_message()
