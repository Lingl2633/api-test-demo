from playwright.sync_api import Page, expect


class LoginPage:

    def __init__(self, page: Page):
        self.page = page
        self.username = page.locator('[data-test="username"]')
        self.password = page.locator('[data-test="password"]')
        self.login_btn = page.get_by_role("button",name="Login")
        self.login_error_msg = page.locator('[data-test="error"]')

    def open(self):
        self.page.goto('/')    # base_url 由 conftest 提供
        return self

    def login(self, username: str, password: str):
        self.username.fill(username)
        self.password.fill(password)
        self.login_btn.click()
        return self

    def expect_error(self, text: str):

        #to_have_text为精确断言，不建议用，目前是只校验关键片段
        expect(self.login_error_msg).to_contain_text(text)