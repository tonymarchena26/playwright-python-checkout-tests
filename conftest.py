import pytest
from playwright.sync_api import Playwright, expect


@pytest.fixture(scope="session", autouse=True)
def configure_playwright(playwright: Playwright) -> None:
    # saucedemo marca sus elementos con data-test="..." (no data-testid),
    # así que se lo indicamos a Playwright para poder usar get_by_test_id().
    playwright.selectors.set_test_id_attribute("data-test")

    # Tiempo máximo que expect() espera a que se cumpla una condición.
    expect.set_options(timeout=10_000)