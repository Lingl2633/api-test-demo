import pytest

from testday1.utils.data_util import load_yaml

POST_DATA= load_yaml("post_data.yaml")


@pytest.mark.parametrize("post_id",POST_DATA["post_ids"])
def test_get_post(post_api,post_id):

    resp = post_api.get_post(post_id)
    assert resp.status_code == 200
    assert resp.json()["id"] == post_id

def test_create_post(post_api):
    resp = post_api.create_post(POST_DATA["create_payload"])
    assert resp.status_code == 201
    assert resp.json()["title"] == POST_DATA["create_payload"]["title"]

@pytest.mark.parametrize("post_id",POST_DATA["post_ids"])
def test_update_post(post_api,post_id):
    payload = {"id": post_id, **POST_DATA["update_payload"]}
    resp = post_api.update_post(post_id, payload)
    assert resp.status_code == 200
    assert resp.json()["id"] == post_id
    assert resp.json()["title"] == POST_DATA["update_payload"]["title"]

@pytest.mark.parametrize("post_id",POST_DATA["post_ids"])
def test_delete_post(post_api,post_id):
    resp = post_api.delete_post(post_id)
    assert resp.status_code == 200


def test_not_found(post_api):
    resp = post_api.get_post(POST_DATA["not_found_id"])
    assert resp.status_code == 404
