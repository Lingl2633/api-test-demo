# api-test-demo
![API Test](https://github.com/Lingl2633/api-test-demo/actions/workflows/api-test.yml/badge.svg)

基于 pytest + requests 的接口自动化测试框架，覆盖文章 CRUD 与登录鉴权两类场景，共 18 条用例。框架按 `utils → api → data → testcases` 四层组织，并自带一个 Flask mock 服务用于验证真实的 token 鉴权链路。

## 技术栈

| 用途 | 技术 |
|---|---|
| 测试框架 | pytest |
| HTTP 请求 | requests（Session 复用连接与 Cookie） |
| 数据驱动 | PyYAML |
| 测试报告 | pytest-html |
| 被测服务 | Flask（本地 mock） |

## 目录结构

```
api-test-demo/
├── pytest.ini                 # pytest 配置：testpaths、标记、报告
├── requirements.txt
├── mock_server/
│   └── app.py                 # 被测服务：登录发 token、token 校验、退出登录
└── testday1/
    ├── conftest.py            # fixture：客户端、业务接口对象、登录 token
    ├── api/
    │   ├── post_api.py        # 文章接口封装
    │   └── auth_api.py        # 鉴权接口封装
    ├── data/
    │   ├── post_data.yaml     # 文章测试数据
    │   └── auth_data.yaml     # 账号数据
    ├── utils/
    │   ├── post_util.py       # 请求底层封装（Session、超时、统一收发）
    │   └── data_util.py       # yaml 读取
    └── testcases/
        ├── test_requestclient.py  # 文章 CRUD 用例（11 条）
        └── test_auth.py           # 鉴权用例（7 条）
```

## 快速开始

```bash
# 1. 安装依赖
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# 2. 启动 mock 服务（保持这个窗口运行）
python mock_server/app.py

# 3. 另开一个终端，执行测试
pytest

# 4. 查看报告
reports/report.html
```

> 注意：`testcases/test_auth.py` 依赖本地 mock 服务，未启动服务时这 7 条用例会因连接失败而报错。文章接口用例访问的是公网测试服务 jsonplaceholder，不依赖本地服务。

## 用例覆盖

| 场景 | 用例数 | 说明 |
|---|---|---|
| 文章查询 | 3 | 参数化校验 3 个不同 id |
| 文章创建 | 1 | 断言 201 与返回字段 |
| 文章更新 | 3 | PUT 全量更新，校验 id 与 title |
| 文章删除 | 3 | DELETE 后断言状态码 |
| 资源不存在 | 1 | 断言 404 |
| 登录成功 / 失败 | 2 | 断言 200 返回 token、401 拒绝 |
| 携带 / 缺失 / 伪造 token | 3 | 覆盖鉴权通过的三种分支 |
| 退出登录 | 2 | 退出后原 token 失效、无 token 退出返回 401 |

## 设计说明

**为什么分四层**

- `utils` 只负责“怎么发请求”：Session 复用、超时控制、JSON 序列化，与业务无关
- `api` 只负责“接口长什么样”：路径、参数、请求方法集中在这里，接口变更时只改一层
- `data` 只负责“用什么数据测”：yaml 与代码分离，改数据不用碰代码
- `testcases` 只负责“测什么”：用例里不出现 URL、不出现请求头，只保留业务动作和断言

**为什么自己写 mock 服务**

公网测试服务无法返回真实 token，无法验证“登录 → 携带凭证 → 访问受保护接口 → 退出失效”这条完整链路。自建 mock 服务后，token 由服务端随机生成并记录，鉴权用例验证的是真实逻辑，而不是写死的假字符串。

**token 如何获取**

`conftest.py` 中的 `token` fixture 以 `scope="session"` 运行：整个测试过程只登录一次，从登录响应中取出 token 并复用。销毁型用例（如退出登录）会在用例内部重新登录获取独立 token，避免影响其他用例。

## 后续规划

- 接入 GitHub Actions，实现提交即跑
- 增加数据库校验，验证数据真实落库
- 补充接口性能基线（响应时间断言）
