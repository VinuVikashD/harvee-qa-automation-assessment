from decimal import Decimal, ROUND_HALF_UP
import re
import pytest
from playwright.sync_api import expect
from config import BASE_URL, STANDARD_USER, TEST_PASSWORD, FIRST_NAME, LAST_NAME, POSTAL_CODE
from tests.pages.login_page import LoginPage
from tests.pages.inventory_page import InventoryPage
from tests.pages.cart_page import CartPage
from tests.pages.checkout_pages import (
    CheckoutInformationPage, CheckoutOverviewPage, CheckoutCompletePage
)


def start_checkout(page):
    LoginPage(page).open(BASE_URL).login(STANDARD_USER, TEST_PASSWORD)
    inventory = InventoryPage(page)
    inventory.expect_loaded()
    inventory.add_product("Sauce Labs Backpack")
    inventory.add_product("Sauce Labs Bike Light")
    inventory.open_cart()
    cart = CartPage(page)
    cart.expect_loaded()
    cart.checkout()
    return CheckoutInformationPage(page)


def test_TC11_checkout_computes_total_and_finishes_order(page):
    info = start_checkout(page)
    info.fill_details(FIRST_NAME, LAST_NAME, POSTAL_CODE)
    info.continue_checkout()

    overview = CheckoutOverviewPage(page)
    expect(page).to_have_url(re.compile(r".*/checkout-step-two\.html$"))

    subtotal = Decimal(str(overview.subtotal()))
    tax = Decimal(str(overview.tax()))
    total = Decimal(str(overview.total()))
    expected = (subtotal + tax).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    assert total == expected, f"Displayed total {total} != subtotal + tax {expected}"

    overview.finish()
    CheckoutCompletePage(page).expect_order_complete()

    # Completion should clear the cart. Verify via cart page, not merely the badge.
    page.locator(".shopping_cart_link").click()
    expect(page.locator(".cart_item")).to_have_count(0)
    expect(page.locator(".shopping_cart_badge")).to_have_count(0)


@pytest.mark.parametrize(
    ("first_name", "last_name", "postal_code", "expected_error"),
    [
        ("", "QA", "600001", "First Name is required"),
        ("Vinu", "", "600001", "Last Name is required"),
        ("Vinu", "QA", "", "Postal Code is required"),
    ],
    ids=["missing-first-name", "missing-last-name", "missing-postal-code"],
)
def test_TC13_checkout_required_fields_validation(
    page, first_name, last_name, postal_code, expected_error
):
    info = start_checkout(page)
    info.fill_details(first_name, last_name, postal_code)
    info.continue_checkout()
    info.expect_error(expected_error)
    expect(page).to_have_url(re.compile(r".*/checkout-step-one\.html$"))
