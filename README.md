# api-test-demo
![API Test](https://github.com/Lingl2633/api-test-demo/actions/workflows/api-test.yml/badge.svg)

![API Test](https://github.com/Lingl2633/api-test-demo/actions/workflows/api-test.yml/badge.svg)

一个接口 + UI 双栈的自动化测试框架示例：接口层用 **pytest + requests**，UI 层用 **Playwright**，
数据统一走 **YAML** 驱动，并接入 **GitHub Actions** 实现提交即测。

- 接口用例：18 条（文章 CRUD + 登录鉴权 + token 校验）
- UI 用例：3 条（登录成功 / 登录失败 / 加入购物车）
- CI：两个并行 job，失败自动上传报告与 trace

## 技术栈

| 用途 | 技术 |
|---|---|
| 测试框架 | pytest |
| HTTP 请求 | requests（Session 复用连接与 Cookie） |
| UI 自动化 | Playwright（pytest-playwright） |
| 数据驱动 | PyYAML |
| 测试报告 | pytest-html |
| 被测服务 | Flask（接口用本地 mock）+ SauceDemo（UI 用公开练习站） |
| 持续集成 | GitHub Actions |

## 目录结构

```
api-test-demo/
├── .github/
│   └── workflows/
│       └── api-test.yml        # CI：接口 job + UI job 并行
├── mock_server/
│   └── app.py                  # 接口被测服务：登录发 token、token 校验、退出登录
├── testday1/                   # 接口自动化
│   ├── conftest.py             # fixture：客户端、业务接口对象、登录 token
│   ├── api/
│   │   ├── post_api.py         # 文章接口封装
│   │   └── auth_api.py         # 鉴权接口封装
│   ├── data/
│   │   ├── post_data.yaml      # 文章测试数据
│   │   └── auth_data.yaml      # 账号与 token 数据
│   ├── utils/
│   │   ├── post_util.py        # 请求底层封装（Session、超时、统一收发）
│   │   └── data_util.py        # yaml 读取
│   └── testcases/
│       ├── test_requestclient.py   # 文章 CRUD 用例
│       └── test_auth.py            # 鉴权用例
├── ui/                         # UI 自动化
│   ├── conftest.py             # fixture：登录页对象
│   ├── pages/
│   │   ├── login_page.py       # 登录页 Page Object
│   │   └── inventory_page.py   # 商品页 Page Object
│   ├── data/
│   │   └── login.yaml          # 登录账号与报错文案
│   ├── utils/
│   │   └── data_util.py        # yaml 读取
│   ├── test_login.py           # 登录用例
│   └── test_cart.py            # 加入购物车用例
├── pytest.ini                  # testpaths、标记、报告、截图与 trace 配置
├── requirements.txt
└── README.md
```

## 快速开始

### 安装

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
playwright install chromium     # UI 用例需要
```

### 跑接口用例

接口中的鉴权用例依赖本地 mock 服务，需要开两个终端：

```bash
# 终端 1：启动被测服务（保持运行）
python mock_server/app.py

# 终端 2：执行接口用例
pytest
```

> `pytest.ini` 中 `testpaths = testday1`，所以直接执行 `pytest` 只跑接口用例。

### 跑 UI 用例

UI 用例访问公开练习站 SauceDemo，不依赖本地服务：

```bash
pytest ui              # 无头模式
pytest ui --headed     # 有头模式，可看到浏览器操作过程
```

### 查看报告

- HTML 报告：`reports/report.html`
- 失败截图与 trace：`test-results/<用例名>/`
- 回放 trace：`playwright show-trace test-results/<用例名>/trace.zip`

## 用例覆盖

### 接口（18 条）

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

### UI（3 条）

| 场景 | 说明 |
|---|---|
| 登录成功 | 断言跳转后商品页标题为 Products |
| 登录失败 | 使用被锁定账号，断言错误提示文案 |
| 加入购物车 | 断言购物车角标从无到 1 |

## 设计说明

### 接口为什么分四层

- `utils` 只负责“怎么发请求”：Session 复用、超时控制、JSON 序列化，与业务无关
- `api` 只负责“接口长什么样”：路径、参数、请求方法集中在这里，接口变更时只改一层
- `data` 只负责“用什么数据测”：yaml 与代码分离，改数据不用碰代码
- `testcases` 只负责“测什么”：用例里不出现 URL、不出现请求头，只保留业务动作和断言

### UI 为什么用 Page Object

每个页面一个类，元素定位写在 `__init__` 里，操作封装成方法（`login`、`add_cart_item`），
断言封装成 `expect_xxx` 方法。页面改版时只改 Page 类，用例完全不动。

定位策略优先级：`data-test` 属性 > `get_by_role` 语义定位 > CSS 选择器 > 文本，避免使用绝对 XPath。

### 为什么自己写 mock 服务

公网测试服务无法返回真实 token，也就无法验证“登录 → 携带凭证 → 访问受保护接口 → 退出失效”
这条完整链路。自建 mock 服务后，token 由服务端随机生成并记录，鉴权用例验证的是真实逻辑，
而不是写死的假字符串。

### token 如何获取

`testday1/conftest.py` 中的 `token` fixture 以 `session` 级别运行：整个测试过程只登录一次，
从登录响应中取出 token 并复用。销毁型用例（如退出登录）会在用例内部重新登录获取独立 token，
避免影响其他用例。

### 稳定性措施

- Playwright 自带自动等待，用例中不使用 `sleep`
- 断言统一用 `expect`，内置重试，避免元素加载慢导致的偶发失败
- 定位优先使用 `data-test` 测试属性，降低前端重构导致的失效
- CI 失败时自动保留截图与 trace，便于复现

## 持续集成

`.github/workflows/api-test.yml` 定义了两种触发与两个并行 job：

| 触发 | 说明 |
|---|---|
| `push` / `pull_request` | 提交即跑 |
| `workflow_dispatch` | 网页手动触发 |
| `schedule` | 每天北京时间 02:00 定时回归 |

| Job | 内容 |
|---|---|
| `test` | 安装依赖 → 后台启动 mock 服务并等待就绪 → 跑接口用例 → 上传 HTML 报告 |
| `ui-test` | 安装依赖 → 安装 chromium → 跑 UI 用例 → 上传截图与 trace |

两个 job 互不依赖，并行执行。

## 已知限制

- 接口的文章用例依赖公网服务 `jsonplaceholder`，网络不稳时可能失败
- UI 用例依赖公网练习站 `saucedemo`，同样受网络影响
- 本地 mock 服务的 token 存在内存中，重启后失效（符合预期）

## 后续规划

- 增加数据库校验，验证数据真实落库
- 为关键接口增加响应时间基线断言
- UI 登录态复用（`storage_state`），跳过重复登录
- 报告接入 Allure，补充趋势与历史对比
