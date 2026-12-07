import re
from playwright.sync_api import expect
from tests.pages.base_page import BasePage


class CartPage(BasePage):
    TITLE = ".title"
    CART_ITEM = ".cart_item"
    CART_ITEM_NAME = ".inventory_item_name"
    CHECKOUT = "#checkout"
    CONTINUE_SHOPPING = "#continue-shopping"

    def expect_loaded(self):
        expect(self.page).to_have_url(re.compile(r".*/cart\.html$"))
        expect(self.page.locator(self.TITLE)).to_have_text("Your Cart")

    def item_names(self) -> list[str]:
        return self.page.locator(self.CART_ITEM_NAME).all_text_contents()

    def remove(self, product_name: str):
        item = self.page.locator(self.CART_ITEM).filter(
            has=self.page.get_by_text(product_name, exact=True)
        )
        item.get_by_role("button", name="Remove").click()

    def checkout(self):
        self.page.locator(self.CHECKOUT).click()
