
import pytest

from ui.pages.inventory_page import InventoryPage
from ui.pages.login_page import LoginPage
from ui.utils.data_util import load_yaml

#STATE_FILE = os.path.join(os.path.dirname(__file__), 'auth_state.json')
LOGIN_DATA = load_yaml("login.yaml")
BASE_URL = "https://www.saucedemo.com"

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "base_url": BASE_URL}

@pytest.fixture
def login_page(page):
    return LoginPage(page).open()

@pytest.fixture(scope='session')
def auth_state(browser,tmp_path_factory):  #tmp_path_factory pytest 自带的fixture，用于创建不可见的临时目录

    #创建不可见文件auth.json
    state_file = tmp_path_factory.mktemp("state") / "auth.json"

    #新建无痕窗口
    ctx = browser.new_context(base_url=BASE_URL)

    #新页面
    page = ctx.new_page()
    #登录
    LoginPage(page).open().login(LOGIN_DATA["login_success"]["username"],
                                 LOGIN_DATA["login_success"]["password"],
                                 )

    InventoryPage(page).expect_loaded()

    #把登录凭证（Cookie、LocadStorage）存到json文件
    ctx.storage_state(path=state_file)
    ctx.close()

    #返回文件路径
    return state_file

@pytest.fixture
def logged_in_page(browser, auth_state):

    #注入登录状态
    ctx = browser.new_context(storage_state=auth_state,base_url=BASE_URL)
    page = ctx.new_page()

    yield page

    ctx.close()


