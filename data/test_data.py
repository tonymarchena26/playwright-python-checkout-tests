import os
from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Product:
    name: str
    slug: str       # parte del data-test del botón: add-to-cart-<slug>
    price: Decimal  # precio esperado según el catálogo


# Credenciales: públicas en saucedemo, pero se pueden sobrescribir por variable
# de entorno para no depender de valores escritos en el código.
STANDARD_USER = os.getenv("SAUCE_USERNAME", "standard_user")
PASSWORD = os.getenv("SAUCE_PASSWORD", "secret_sauce")

BACKPACK = Product("Sauce Labs Backpack", "sauce-labs-backpack", Decimal("29.99"))
BIKE_LIGHT = Product("Sauce Labs Bike Light", "sauce-labs-bike-light", Decimal("9.99"))

# Supuesto: saucedemo aplica un impuesto del 8 % sobre el subtotal.
TAX_RATE = Decimal("0.08")

SHIPPING_INFO = {"first_name": "Anthony", "last_name": "Marchena", "postal_code": "28001"}