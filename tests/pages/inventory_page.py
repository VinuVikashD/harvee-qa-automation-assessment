import re
from playwright.sync_api import expect
from tests.pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = ".title"
    SORT = '[data-test="product-sort-container"]'
    PRODUCT = ".inventory_item"
    PRODUCT_NAME = ".inventory_item_name"
    PRODUCT_PRICE = ".inventory_item_price"
    CART_BADGE = ".shopping_cart_badge"
    CART_LINK = ".shopping_cart_link"
    MENU_BUTTON = "#react-burger-menu-btn"
    LOGOUT_LINK = "#logout_sidebar_link"

    def expect_loaded(self):
        expect(self.page).to_have_url(re.compile(r".*/inventory\.html$"))
        expect(self.page.locator(self.TITLE)).to_have_text("Products")

    def sort(self, option_value: str):
        self.page.locator(self.SORT).select_option(option_value)

    def prices(self) -> list[float]:
        values = self.page.locator(self.PRODUCT_PRICE).all_text_contents()
        return [float(value.replace("$", "").strip()) for value in values]

    def names(self) -> list[str]:
        return self.page.locator(self.PRODUCT_NAME).all_text_contents()

    def add_product(self, product_name: str):
        item = self.page.locator(self.PRODUCT).filter(has=self.page.get_by_text(product_name, exact=True))
        item.get_by_role("button", name="Add to cart").click()

    def remove_product(self, product_name: str):
        item = self.page.locator(self.PRODUCT).filter(has=self.page.get_by_text(product_name, exact=True))
        item.get_by_role("button", name="Remove").click()

    def cart_count(self) -> int:
        badge = self.page.locator(self.CART_BADGE)
        return int(badge.inner_text()) if badge.count() else 0

    def open_cart(self):
        self.page.locator(self.CART_LINK).click()

    def logout(self):
        self.page.locator(self.MENU_BUTTON).click()
        self.page.locator(self.LOGOUT_LINK).click()
