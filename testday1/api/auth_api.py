class AuthApi:
    def __init__(self, client):
        self.client = client

    #登录
    def login(self, username: str, password: str):
        return self.client.post("/login", {"username": username, "password": password})

    #拿着 token 查询当前登录用户的信息
    def profile(self, token: str = None):
        headers = {"Authorization": f"Bearer {token}"} if token else None
        return self.client.get("/profile", headers=headers)

    #退出登录
    def logout(self, token: str = None):
        headers = {"Authorization": f"Bearer {token}"} if token else None
        return self.client.post("/logout", {}, headers=headers)
