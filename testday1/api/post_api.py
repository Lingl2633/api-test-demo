


class PostApi:
    def __init__(self,client):
        self.client = client

    def get_post(self,postid:int):
        return self.client.get(f"/posts/{postid}")

    def create_post(self,data:dict):
        return self.client.post("/posts",data)

    def update_post(self,postid:int,data:dict):
        return self.client.put(f"/posts/{postid}",data)

    def delete_post(self,postid:int):
        return self.client.delete(f"/posts/{postid}")



