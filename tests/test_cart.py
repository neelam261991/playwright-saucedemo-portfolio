
from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_add_single_product_to_cart(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    # 1. Login karein
    page.goto("https://saucedemo.com")
    login_page.login("standard_user", "secret_sauce")

    # 2. Pehla product (index 0) add karein
    inventory_page.add_product_by_index(0)

    # 3. Verify karein ki cart count "1" ho gaya hai
    assert inventory_page.get_cart_count() == "1"

def test_add_multiple_products_by_index(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    page.goto("https://saucedemo.com")
    login_page.login("standard_user", "secret_sauce")

    # 3rd product (index 2) aur 6th product (index 5) add karein
    inventory_page.add_product_by_index(2)
    inventory_page.add_product_by_index(5)

    # Verify karein ki cart count "2" ho gaya hai
    assert inventory_page.get_cart_count() == "2"

def test_remove_product_from_inventory(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    page.goto("https://saucedemo.com")
    login_page.login("standard_user", "secret_sauce")

    # Pehle add karein, phir remove karein
    inventory_page.add_product_by_index(0)
    assert inventory_page.get_cart_count() == "1"

    inventory_page.remove_product_by_index(0)
    assert inventory_page.get_cart_count() == "0"

def test_verify_added_item_in_cart_page(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    page.goto("https://saucedemo.com")
    login_page.login("standard_user", "secret_sauce")

    # 1st product ka naam save karein aur cart mein add karein
    expected_name = inventory_page.get_product_name_by_index(0)
    inventory_page.add_product_by_index(0)

    # Cart page kholein aur verify karein ki wahi product cart mein hai
    inventory_page.open_cart()
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    expect(page.locator(".inventory_item_name")).to_have_text(expected_name)

def test_sort_low_to_high_and_add_cheapest_product(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    page.goto("https://saucedemo.com")
    login_page.login("standard_user", "secret_sauce")

    # Price Low to High sort karein aur sabse sasta (1st) product add karein
    inventory_page.sort_products("lohi")
    inventory_page.add_product_by_index(0)

    assert inventory_page.get_cart_count() == "1"
    # SauceDemo par sabse sasta product "Sauce Labs Onesie" hota hai
    assert inventory_page.get_product_name_by_index(0) == "Sauce Labs Onesie"

def test_add_product_from_details_page(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    page.goto("https://saucedemo.com")
    login_page.login("standard_user", "secret_sauce")

    # 2nd product (index 1) ke naam par click karke details page kholein
    inventory_page.open_product_details_by_index(1)

    # Details page par "Add to cart" button par click karein
    page.locator("#add-to-cart").click()

    assert inventory_page.get_cart_count() == "1"

def test_remove_item_from_cart_page(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    page.goto("https://saucedemo.com")
    login_page.login("standard_user", "secret_sauce")

    # Product add karein aur cart page kholein
    inventory_page.add_product_by_index(0)
    inventory_page.open_cart()

    # Cart page ke andar "Remove" button par click karein
    page.locator(".cart_button").click()

    assert inventory_page.get_cart_count() == "0"

