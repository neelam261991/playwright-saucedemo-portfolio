from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        # Locators
        self.add_to_cart_buttons = page.locator(".btn_inventory")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_icon = page.locator(".shopping_cart_link")
        self.sort_dropdown = page.locator(".product_sort_container")
        self.product_names = page.locator(".inventory_item_name")

    # Actions
    def add_product_by_index(self, index: int):
        # Index 0 matlab 1st product, 2 matlab 3rd product
        self.add_to_cart_buttons.nth(index).click()

    def remove_product_by_index(self, index: int):
        # Same button par dubara click karne se item remove ho jata hai
        self.add_to_cart_buttons.nth(index).click()

    def get_cart_count(self):
        if self.cart_badge.is_visible():
            return self.cart_badge.inner_text()
        return "0"

    def open_cart(self):
        self.cart_icon.click()

    def sort_products(self, option_value: str):
        # "lohi" = Price (low to high), "hilo" = Price (high to low)
        self.sort_dropdown.select_option(option_value)

    def get_product_name_by_index(self, index: int):
        return self.product_names.nth(index).inner_text()

    def open_product_details_by_index(self, index: int):
        self.product_names.nth(index).click()

        
