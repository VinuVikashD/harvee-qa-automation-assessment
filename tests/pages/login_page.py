from playwright.sync_api import expect
from tests.pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = "#user-name"
    PASSWORD = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR = '[data-test="error"]'

    def open(self, base_url: str):
        self.page.goto(base_url, wait_until="domcontentloaded")
        return self

    def login(self, username: str, password: str):
        self.page.locator(self.USERNAME).fill(username)
        self.page.locator(self.PASSWORD).fill(password)
        self.page.locator(self.LOGIN_BUTTON).click()

    def expect_error(self, message: str):
        expect(self.page.locator(self.ERROR)).to_contain_text(message)
