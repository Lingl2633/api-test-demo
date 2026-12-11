import requests


class RequestMinclient:
    def __init__(self,base_url: str,timeout: int = 10):
        self.base_url = base_url.rstrip('/')
        self.timesout = timeout
        self.session = requests.Session()

    def get(self,path: str,auth: tuple = None,headers: dict=None):    #xxx = None 可传可不传，不会导致原调用报错
        return self.session.get(self.base_url + path,auth = auth,headers=headers, timeout=self.timesout)

    def post(self,path: str,data: dict,headers: dict=None):
        return self.session.post(self.base_url + path,json=data,headers=headers,timeout=self.timesout)

    def put(self,path: str,data: dict):
        return self.session.put(self.base_url + path,json=data,timeout=self.timesout)

    def show(self,path: str):
        resp = self.get(path)
        print(resp.status_code,resp.text[:50])
        return resp

    def delete(self, path: str):
        return self.session.delete(self.base_url + path, timeout=self.timesout)

    def close(self):
        self.session.close()

