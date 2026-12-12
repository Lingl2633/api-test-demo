
from ui.pages.inventory_page import InventoryPage
from ui.utils.data_util import load_yaml

LOGIN_DATA = load_yaml("login.yaml")

#登录成功
def test_login_success(login_page):

    #登录
    login_page.login(LOGIN_DATA["login_success"]["username"],LOGIN_DATA["login_success"]["password"])

    #登录成功断言
    InventoryPage(login_page.page).expect_loaded()


#登录失败
def test_login_fail(login_page):

    login_page.login(LOGIN_DATA["login_fail"]["username"],LOGIN_DATA["login_fail"]["password"])
    login_page.expect_error(LOGIN_DATA["error_msg"])

