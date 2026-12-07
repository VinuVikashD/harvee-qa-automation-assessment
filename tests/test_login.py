import pytest
from playwright.sync_api import expect
from config import BASE_URL, STANDARD_USER, LOCKED_USER, TEST_PASSWORD
from tests.pages.login_page import LoginPage
from tests.pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_TC01_standard_user_can_log_in(page):
    LoginPage(page).open(BASE_URL).login(STANDARD_USER, TEST_PASSWORD)
    InventoryPage(page).expect_loaded()


@pytest.mark.negative
def test_TC02_locked_out_user_sees_error(page):
    login = LoginPage(page).open(BASE_URL)
    login.login(LOCKED_USER, TEST_PASSWORD)
    login.expect_error("Sorry, this user has been locked out.")
    expect(page).to_have_url(BASE_URL + "/")
