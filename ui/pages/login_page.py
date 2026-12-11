from playwright.sync_api import Page, expect


class LoginPage:

    URL = "https://www.saucedemo.com/"
    def __init__(self, page: Page):
        self.page = page
        self.username = page.locator('[data-test="username"]')
        self.password = page.locator('[data-test="password"]')
        self.login_btn = page.get_by_role("button",name="Login")
        self.login_error_msg = page.locator('[data-test="error"]')

    def open(self):
        self.page.goto(self.URL)
        return self

    def login(self, username: str, password: str):
        self.username.fill(username)
        self.password.fill(password)
        self.login_btn.click()
        return self

    def expect_error(self, text: str):
        expect(self.login_error_msg).to_have_text(text)