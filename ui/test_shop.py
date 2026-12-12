from playwright.sync_api import expect

SHOP = "http://127.0.0.1:5000/shop"
def test_shop_list(page):
    page.goto(SHOP)
    expect(page.locator('#list')).to_contain_text("香蕉")

def test_shop_api_500(page):
    page.route("**/api/products",lambda r: r.fulfill(status= 500,json={"msg": "error"}))
    page.goto(SHOP)

    #断言元素可见
    expect(page.locator("#error")).to_be_visible()

#空数据
def test_shop_empty(page):
    page.route("**/api/products",lambda r: r.fulfill(json=[]))
    page.goto(SHOP)

    #断言数据被修改
    expect(page.locator("#list")).to_have_text("")

#超时
def test_shop_timeout(page):
    page.route("**/api/products",lambda r: r.fulfill(status= 504,body="timout"))
    page.goto(SHOP)

    expect(page.locator("#error")).to_be_visible()

def test_shop_calls_products_api(page):
    with page.expect_response("**/api/products") as resp_info:
        page.goto(SHOP)

    resp = resp_info.value

    assert resp.status == 200
    assert resp.json()[1]['name'] == '香蕉'