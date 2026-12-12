# 导入 secrets 模块：Python 自带的随机数工具，专门用来生成 token、密钥这类安全相关的随机字符串
import secrets

# 从 flask 里导入 3 个东西：
# Flask   —— 应用对象，整个服务的入口
# jsonify —— 把 Python 字典转成 JSON 格式的响应
# request —— 代表"进来的这一次请求"，可以读请求头、请求体
from flask import Flask, jsonify, request

# 创建 Flask 应用。__name__ 是当前文件的名字，Flask 用它来定位资源
app = Flask(__name__)

# 模拟"用户表"，相当于数据库里的一条记录：用户名 -> 密码
# 真实项目这里会去查 MySQL / Redis，我们先用字典代替
USERS = {"tester": "123456"}

# 模拟"服务端保存的 token 表"：token -> 用户名
# 用户登录成功后，token 存到这里；后续请求带着 token 来，就查这个字典验证
TOKENS = {}


# 装饰器：把这个函数注册成 POST /login 接口
# 只要有人用 POST 方法访问 http://127.0.0.1:5000/login，就会执行下面的 login()
@app.post("/login")
def login():
    # 读取请求体里的 JSON，转成 Python 字典
    # silent=True 表示"如果请求体不是合法 JSON，也不要报错，返回 None"
    # `or {}` 是兜底：如果拿到 None，就用空字典，避免后面 body.get() 报错
    body = request.get_json(silent=True) or {}

    # 从字典里取用户名和密码；没传这个字段就返回 None
    username = body.get("username")
    password = body.get("password")

    # USERS.get(username) 查这个用户的正确密码
    # 用户不存在时返回 None；密码对不上时两者不相等 —— 两种情况都进 if
    if USERS.get(username) != password:
        # jsonify(...) 生成 JSON 响应
        # 逗号后面的 401 是 HTTP 状态码，表示"认证失败"
        return jsonify({"msg": "用户名或密码错误"}), 401

    # 登录成功：生成一个随机 token
    # token_hex(16) 会生成 32 个十六进制字符，例如 "3f9a1c..."
    # 关键点：每次登录都不一样，这才叫"真 token"
    token = secrets.token_hex(16)

    # 把 token 和用户名存进"服务端 token 表"，相当于记录"这个 token 属于谁"
    TOKENS[token] = username

    # 把 token 返回给客户端；不写状态码默认就是 200
    return jsonify({"token": token}), 200


# 注册 GET /profile 接口
@app.get("/profile")
def profile():
    # 从请求头里取 Authorization 字段；第二个参数 "" 表示没这个头时返回空字符串
    auth = request.headers.get("Authorization", "")

    # 正常格式是 "Bearer xxxxx"
    # 如果连 "Bearer " 开头都不是，说明根本没带 token，直接 401
    if not auth.startswith("Bearer "):
        return jsonify({"msg": "缺少 token"}), 401

    # 去掉前面的 "Bearer "，只留 token 本身
    # 例如 "Bearer abc123" -> "abc123"
    token = auth.removeprefix("Bearer ")

    # 拿 token 去"服务端 token 表"里查对应的用户名
    # 查不到就返回 None，说明这个 token 是伪造的或者已经失效
    username = TOKENS.get(token)
    if not username:
        return jsonify({"msg": "token 无效"}), 401

    # 验证通过，返回用户信息
    return jsonify({"username": username}), 200


# 注册 POST /logout 接口
@app.post("/logout")
def logout():
    auth = request.headers.get("Authorization", "")

    # 1. 没带 token，认证失败
    if not auth.startswith("Bearer "):
        return jsonify({"msg": "缺少 token"}), 401

    token = auth.removeprefix("Bearer ")

    # 2. token 不存在或已失效，同样返回 401
    if token not in TOKENS:
        return jsonify({"msg": "token 无效"}), 401

    # 3. 校验通过，作废这个 token
    TOKENS.pop(token)

    return jsonify({"msg": "ok"}), 200

@app.get("/shop")
def shop():
    return """
    <html><body>
      <h1>商品列表</h1>
      <div id="list"></div>
      <div id="error" style="display:none;color:red">加载失败，请稍后重试</div>
      <script>
        fetch('/api/products')
          .then(r => { if (!r.ok) throw new Error('fail'); return r.json(); })
          .then(d => { document.getElementById('list').innerText = d.map(p => p.name).join(','); })
          .catch(() => { document.getElementById('error').style.display = 'block'; });
      </script>
    </body></html>
    """

@app.get("/api/products")
def products():
    return jsonify([{"name": "苹果"}, {"name": "香蕉"}])


# 只有"直接运行这个文件"时才启动服务
# 如果这个文件被别的文件 import，下面的代码不会执行
if __name__ == "__main__":
    # host="127.0.0.1" 表示只允许本机访问
    # port=5000 是端口号，访问地址就是 http://127.0.0.1:5000
    # debug=False 必须关掉：debug=True 会启动额外的重载进程，测试时不好停止
    app.run(host="127.0.0.1", port=5000, debug=False)
