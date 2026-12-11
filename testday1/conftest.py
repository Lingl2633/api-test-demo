import pytest

from testday1.api.auth_api import AuthApi
from testday1.api.post_api import PostApi
from testday1.utils.data_util import load_yaml
from testday1.utils.post_util import RequestMinclient

AUTH_DATA = load_yaml("auth_data.yaml")

@pytest.fixture(scope='session')
def client():
    client = RequestMinclient("https://jsonplaceholder.typicode.com/")
    yield client
    client.close()

@pytest.fixture(scope='session')
def post_api(client):
    return PostApi(client)


@pytest.fixture(scope="session")
def api_client():
    c = RequestMinclient("http://127.0.0.1:5000/")
    yield c
    c.close()

@pytest.fixture(scope="session")
def auth_api(api_client):
    return AuthApi(api_client)


@pytest.fixture(scope="session")
def token(auth_api):
    resp = auth_api.login(AUTH_DATA["login_success"]["username"], AUTH_DATA["login_success"]["password"])
    assert resp.status_code == 200
    return resp.json()["token"]        # ← 真的从响应里取