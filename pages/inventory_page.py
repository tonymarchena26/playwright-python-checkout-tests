import re

from playwright.sync_api import Page, expect


class InventoryPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.title = page.get_by_test_id("title")
        self.cart_link = page.get_by_test_id("shopping-cart-link")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")

    def expect_loaded(self) -> None:
        expect(self.page).to_have_url(re.compile(r"/inventory\.html$"))
        expect(self.title).to_have_text("Products")

    def add_to_cart(self, product_slug: str) -> None:
        self.page.get_by_test_id(f"add-to-cart-{product_slug}").click()

    def open_cart(self) -> None:
        self.cart_link.click()