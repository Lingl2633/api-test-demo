from testday1.utils.data_util import load_yaml

AUTH_DATA = load_yaml("auth_data.yaml")

#登录成功
def test_login_success(auth_api):
    data = AUTH_DATA["login_success"]
    res = auth_api.login(data["username"], data["password"])
    assert res.status_code == 200
    assert res.json()["token"]

#登录失败
def test_login_failed(auth_api):
    data = AUTH_DATA["login_failed"]
    res = auth_api.login(data["username"], data["password"])
    assert res.status_code == 401

#真token
def test_profile_with_token(auth_api, token):
    res = auth_api.profile(token)
    assert res.status_code == 200
    assert res.json()["username"] == "tester"

#无token
def test_profile_without_token(auth_api):
    res = auth_api.profile()
    assert res.status_code == 401

#假token
def test_profile_bad_token(auth_api):
    res = auth_api.profile("fake")
    assert res.status_code == 401


def test_logout_success(auth_api):
    # 销毁型用例不能用共享的 token，否则会影响其他用例
    token = auth_api.login("tester", "123456").json()["token"]

    assert auth_api.logout(token).status_code == 200
    # 退出后同一个 token 不能再用
    assert auth_api.profile(token).status_code == 401


def test_logout_without_token(auth_api):
    assert auth_api.logout().status_code == 401
