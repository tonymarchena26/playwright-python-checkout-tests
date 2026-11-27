import re

from playwright.sync_api import Page, expect


class CartPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.item_names = page.get_by_test_id("inventory-item-name")
        self.checkout_button = page.get_by_test_id("checkout")

    def expect_products(self, names: list[str]) -> None:
        expect(self.page).to_have_url(re.compile(r"/cart\.html$"))
        expect(self.item_names).to_have_text(names)

    def checkout(self) -> None:
        self.checkout_button.click()