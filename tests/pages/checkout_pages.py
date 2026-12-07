from playwright.sync_api import expect
from tests.pages.base_page import BasePage


class CheckoutInformationPage(BasePage):
    FIRST_NAME = "#first-name"
    LAST_NAME = "#last-name"
    POSTAL_CODE = "#postal-code"
    CONTINUE = "#continue"
    CANCEL = "#cancel"
    ERROR = '[data-test="error"]'

    def fill_details(self, first_name: str, last_name: str, postal_code: str):
        self.page.locator(self.FIRST_NAME).fill(first_name)
        self.page.locator(self.LAST_NAME).fill(last_name)
        self.page.locator(self.POSTAL_CODE).fill(postal_code)

    def continue_checkout(self):
        self.page.locator(self.CONTINUE).click()

    def expect_error(self, expected: str):
        expect(self.page.locator(self.ERROR)).to_contain_text(expected)


class CheckoutOverviewPage(BasePage):
    SUBTOTAL = ".summary_subtotal_label"
    TAX = ".summary_tax_label"
    TOTAL = ".summary_total_label"
    FINISH = "#finish"
    CANCEL = "#cancel"

    def amount(self, selector: str) -> float:
        text = self.page.locator(selector).inner_text()
        return float(text.split("$")[-1].strip())

    def subtotal(self) -> float:
        return self.amount(self.SUBTOTAL)

    def tax(self) -> float:
        return self.amount(self.TAX)

    def total(self) -> float:
        return self.amount(self.TOTAL)

    def finish(self):
        self.page.locator(self.FINISH).click()


class CheckoutCompletePage(BasePage):
    HEADER = ".complete-header"
    BACK_HOME = "#back-to-products"

    def expect_order_complete(self):
        expect(self.page.locator(self.HEADER)).to_have_text("Thank you for your order!")
