from playwright.sync_api import Page, expect


class InventoryPage:
    def __init__(self,page: Page):
        self.page = page
        self.title = page.locator('.title')
        self.cart_badge = page.locator(".shopping_cart_badge")


    def expect_loaded(self):
        expect(self.title).to_have_text('Products')

    def add_cart_item(self):
        self.page.get_by_role("button",name='Add to cart').first.click()
        return self

    def expect_cart_count(self,count: int):
        expect(self.cart_badge).to_have_text(str(count))


