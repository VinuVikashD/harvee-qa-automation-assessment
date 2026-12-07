from playwright.sync_api import expect
from config import BASE_URL, STANDARD_USER, TEST_PASSWORD
from tests.pages.login_page import LoginPage
from tests.pages.inventory_page import InventoryPage
from tests.pages.cart_page import CartPage


def logged_in_inventory(page):
    LoginPage(page).open(BASE_URL).login(STANDARD_USER, TEST_PASSWORD)
    inventory = InventoryPage(page)
    inventory.expect_loaded()
    return inventory


def test_TC05_sort_price_low_to_high_orders_entire_list(page):
    inventory = logged_in_inventory(page)
    inventory.sort("lohi")
    displayed_prices = inventory.prices()
    assert len(displayed_prices) > 1, "Expected multiple products to validate sorting"
    assert displayed_prices == sorted(displayed_prices), (
        f"Price list is not fully ascending: {displayed_prices}"
    )


def test_TC08_add_two_items_remove_one_and_verify_cart(page):
    inventory = logged_in_inventory(page)
    inventory.add_product("Sauce Labs Backpack")
    inventory.add_product("Sauce Labs Bike Light")
    assert inventory.cart_count() == 2

    inventory.remove_product("Sauce Labs Backpack")
    assert inventory.cart_count() == 1

    inventory.open_cart()
    cart = CartPage(page)
    cart.expect_loaded()
    assert cart.item_names() == ["Sauce Labs Bike Light"]


def test_TC06_sort_price_high_to_low_orders_entire_list(page):
    inventory = logged_in_inventory(page)
    inventory.sort("hilo")
    displayed_prices = inventory.prices()
    assert len(displayed_prices) > 1, "Expected multiple products to validate sorting"
    assert displayed_prices == sorted(displayed_prices, reverse=True), (
        f"Price list is not fully descending: {displayed_prices}"
    )
