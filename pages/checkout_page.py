import re
from decimal import Decimal

from playwright.sync_api import Page, expect


def parse_money(text: str) -> Decimal:
    """Extrae el importe de textos como 'Item total: $39.98' o '$29.99'."""
    match = re.search(r"\$(\d+\.\d{2})", text)
    if not match:
        raise ValueError(f"No se encontró un importe en: {text!r}")
    return Decimal(match.group(1))


class CheckoutInfoPage:
    """Paso 1 del checkout: datos de envío."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.first_name = page.get_by_test_id("firstName")
        self.last_name = page.get_by_test_id("lastName")
        self.postal_code = page.get_by_test_id("postalCode")
        self.continue_button = page.get_by_test_id("continue")
        self.error = page.get_by_test_id("error")

    def expect_loaded(self) -> None:
        expect(self.page).to_have_url(re.compile(r"/checkout-step-one\.html$"))

    def fill_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)

    def submit(self) -> None:
        self.continue_button.click()


class CheckoutOverviewPage:
    """Paso 2 del checkout: resumen con importes."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.item_prices = page.get_by_test_id("inventory-item-price")
        self.subtotal = page.get_by_test_id("subtotal-label")
        self.tax = page.get_by_test_id("tax-label")
        self.total = page.get_by_test_id("total-label")
        self.finish_button = page.get_by_test_id("finish")

    def expect_loaded(self, expected_items: int) -> None:
        expect(self.page).to_have_url(re.compile(r"/checkout-step-two\.html$"))
        # Esperar a que estén todos los precios antes de leerlos: evita leer
        # la lista a medio pintar (un falso fallo típico).
        expect(self.item_prices).to_have_count(expected_items)

    def get_item_prices(self) -> list[Decimal]:
        return [parse_money(t) for t in self.item_prices.all_inner_texts()]

    def get_subtotal(self) -> Decimal:
        return parse_money(self.subtotal.inner_text())

    def get_tax(self) -> Decimal:
        return parse_money(self.tax.inner_text())

    def get_total(self) -> Decimal:
        return parse_money(self.total.inner_text())

    def finish(self) -> None:
        self.finish_button.click()


class CheckoutCompletePage:
    """Confirmación del pedido."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.header = page.get_by_test_id("complete-header")

    def expect_order_confirmed(self) -> None:
        expect(self.page).to_have_url(re.compile(r"/checkout-complete\.html$"))
        expect(self.header).to_have_text("Thank you for your order!")