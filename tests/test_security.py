from playwright.sync_api import expect
from config import BASE_URL, STANDARD_USER, TEST_PASSWORD
from tests.pages.login_page import LoginPage
from tests.pages.inventory_page import InventoryPage


def test_TC20_logged_out_user_cannot_open_inventory_by_url(page):
    LoginPage(page).open(BASE_URL).login(STANDARD_USER, TEST_PASSWORD)
    inventory = InventoryPage(page)
    inventory.expect_loaded()
    inventory.logout()

    # Direct navigation after logout must return to the login page.
    page.goto(f"{BASE_URL}/inventory.html", wait_until="domcontentloaded")
    expect(page).to_have_url(BASE_URL + "/")
    expect(page.locator("#login-button")).to_be_visible()
