from decimal import ROUND_HALF_UP, Decimal

import pytest
from playwright.sync_api import Page, expect

from data.test_data import (
    BACKPACK, BIKE_LIGHT, PASSWORD, SHIPPING_INFO, STANDARD_USER, TAX_RATE,
)
from pages.cart_page import CartPage
from pages.checkout_page import (
    CheckoutCompletePage, CheckoutInfoPage, CheckoutOverviewPage,
)
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

PRODUCTS = [BACKPACK, BIKE_LIGHT]


@pytest.fixture
def checkout_with_products(page: Page) -> Page:
    """Precondición común: usuario logueado, 2 productos en el carrito
    y en el paso 1 del checkout. Cada test empieza con un navegador limpio."""
    login = LoginPage(page)
    login.open()
    login.login(STANDARD_USER, PASSWORD)

    inventory = InventoryPage(page)
    inventory.expect_loaded()
    for product in PRODUCTS:
        inventory.add_to_cart(product.slug)
    expect(inventory.cart_badge).to_have_text(str(len(PRODUCTS)))
    inventory.open_cart()

    cart = CartPage(page)
    cart.expect_products([p.name for p in PRODUCTS])
    cart.checkout()

    CheckoutInfoPage(page).expect_loaded()
    return page


def test_compra_completa_con_total_correcto(checkout_with_products: Page) -> None:
    """Positivo: la compra se completa y se cobra el importe correcto."""
    page = checkout_with_products

    info = CheckoutInfoPage(page)
    info.fill_info(**SHIPPING_INFO)
    info.submit()

    overview = CheckoutOverviewPage(page)
    overview.expect_loaded(expected_items=len(PRODUCTS))

    # 1. Los precios del resumen son los del catálogo (el orden no importa).
    prices = overview.get_item_prices()
    assert sorted(prices) == sorted(p.price for p in PRODUCTS)

    # 2. Subtotal, impuesto y total calculados de forma independiente.
    expected_subtotal = sum(prices, Decimal("0"))
    expected_tax = (expected_subtotal * TAX_RATE).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    assert overview.get_subtotal() == expected_subtotal
    assert overview.get_tax() == expected_tax
    assert overview.get_total() == expected_subtotal + expected_tax

    # 3. El pedido se confirma y el carrito queda vacío.
    overview.finish()
    CheckoutCompletePage(page).expect_order_confirmed()
    expect(InventoryPage(page).cart_badge).to_have_count(0)


@pytest.mark.parametrize(
    ("campo_vacio", "mensaje_esperado"),
    [
        ("first_name", "Error: First Name is required"),
        ("last_name", "Error: Last Name is required"),
        ("postal_code", "Error: Postal Code is required"),
    ],
    ids=["sin_nombre", "sin_apellido", "sin_codigo_postal"],
)
def test_checkout_no_avanza_con_datos_incompletos(
    checkout_with_products: Page, campo_vacio: str, mensaje_esperado: str
) -> None:
    """Negativo: con un campo obligatorio vacío no se puede continuar."""
    page = checkout_with_products
    datos = {**SHIPPING_INFO, campo_vacio: ""}

    info = CheckoutInfoPage(page)
    info.fill_info(**datos)
    info.submit()

    expect(info.error).to_have_text(mensaje_esperado)
    info.expect_loaded()  # seguimos en el paso 1: no se avanzó al resumen