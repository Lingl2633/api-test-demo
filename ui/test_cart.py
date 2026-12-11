
from ui.pages.inventory_page import InventoryPage
from ui.pages.login_page import LoginPage
from ui.utils.data_util import load_yaml

LOGIN_DATA = load_yaml("login.yaml")

# 添加商品
def test_add_cart(page):
    LoginPage(page).open().login(LOGIN_DATA["login_success"]["username"],
                                 LOGIN_DATA["login_success"]["password"],
                                 )

    inventory_page = InventoryPage(page)

    # 断言是否登录成功
    inventory_page.expect_loaded()
    # 添加商品

    inventory_page.add_cart_item()

    # 断言商品数量
    inventory_page.expect_cart_count(1)