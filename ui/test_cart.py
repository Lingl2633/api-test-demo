
from ui.pages.inventory_page import InventoryPage
from ui.utils.data_util import load_yaml


# 添加商品
def test_add_cart(logged_in_page):

    page = logged_in_page

    page.goto("/inventory.html")

    inventory_page = InventoryPage(page)

    # 断言是否登录成功
    inventory_page.expect_loaded()
    # 添加商品

    inventory_page.add_cart_item()

    # 断言商品数量
    inventory_page.expect_cart_count(1)