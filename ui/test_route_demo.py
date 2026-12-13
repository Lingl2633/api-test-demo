from playwright.sync_api import expect


#route.abort()中断请求
#route.fulfill(json=[])返回假数据
#`**/**` 是通配符，`**/*.jpg` 匹配所有 jpg 请求，`**/inventory.html` 匹配该路径


def test_image_blocked_page_still_works(logged_in_page):
    """图片加载失败，页面核心功能不受影响"""
    page = logged_in_page
    abort_url = []

    #把拦截的url放到数组中，记录是否有拦截
    def abort_num(route):
        abort_url.append(route.request.url)
        route.abort()

    #中断所有.jpg请求
    page.route("**/*.jpg", abort_num)
    page.on("request", lambda req: print(req.resource_type, req.url) if req.resource_type == "image" else None)
    page.goto("/inventory.html")
    page.wait_for_load_state("networkidle")  # ← 等网络安静下来

    #abort_url为空的话就是假，例如1==2 那么断言失败，后面不再执行，断言失败后换.png等后缀；反之断言成功
    assert abort_url, "没有拦截到任何 jpg，说明匹配规则写错了"

    #添加购物车并断言
    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")


def test_inventory_server_error(logged_in_page):
    """服务端 500，验证错误页"""
    page = logged_in_page
    page.route(
        "**/inventory.html",
        lambda r: r.fulfill(status=500, body="<h1>Server Error</h1>", content_type="text/html"),
    )
    resp = page.goto("/inventory.html")
    assert resp.status == 500

    #验证页面内容确实被伪造了
    expect(page.locator("h1")).to_have_text("Server Error")
