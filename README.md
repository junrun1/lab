# 实验室预约系统 lab-agent

基于 **FastAPI + Vue 3** 的前后端分离实验室管理系统，实现用户认证、实验室信息管理、实验室设备管理与图片上传，后端统一响应结构与 JWT 权限校验。

> 当前进度：用户 / 实验室 / 设备 / 文件四个模块已完成并可联调；**预约模块尚未开发**。

## 技术栈

| 层次 | 技术 |
|---|---|
| 后端框架 | FastAPI 0.115、Uvicorn 0.34 |
| 数据访问 | SQLAlchemy 2.0（`Mapped` / `mapped_column` 声明式映射）、PyMySQL |
| 参数校验 | Pydantic v2 + pydantic-settings（从 `.env` 读取配置） |
| 认证 | PyJWT（HS256）、OAuth2PasswordBearer、bcrypt 密码哈希 |
| 数据库 | MySQL 8 |
| 前端框架 | Vue 3.5（`<script setup>`）、Vue Router 5 |
| UI 组件 | Element Plus 2.14、@element-plus/icons-vue |
| 构建工具 | Vite 8（`/api`、`/uploads` 代理到后端 8000 端口） |
| 请求库 | axios（统一封装响应拦截） |

## 功能

- **认证**：注册、登录，签发 JWT；前端路由守卫校验 token，未登录跳转登录页
- **用户管理**：个人资料查看与修改、修改密码、管理员对用户的增删改查、角色（`admin` / `student`）与状态（启用 / 禁用）
- **实验室管理**：分页 + 关键字搜索、新增 / 编辑 / 删除；实验室名称唯一、容量与状态约束
- **设备管理**：分页 + 关键字搜索（名称 / 型号）、按实验室筛选、增删改；列表回显所属实验室名称
- **文件上传**：限制扩展名与大小（100 MB），上传后返回可访问的 `/uploads/xxx` 地址，供实验室封面与设备图片使用
- **权限控制**：`get_current_user` 校验 token 有效性与用户状态，`get_current_admin` 限制管理类接口

## 目录结构

```
lab-agent/
├── backend/
│   ├── app/
│   │   ├── api/            # 路由：auth / user / lab / equipment / files
│   │   ├── common/         # 统一响应结构、全局异常处理
│   │   ├── dependencies/   # JWT 鉴权依赖（current_user / current_admin）
│   │   ├── models/         # SQLAlchemy 模型：User / Lab / Equipment
│   │   ├── schemas/        # Pydantic 请求与响应模型
│   │   ├── services/       # 业务逻辑层
│   │   ├── utils/          # JWT、密码哈希
│   │   ├── config.py       # 配置与上传目录、允许的扩展名
│   │   ├── database.py     # 引擎、会话、Base
│   │   └── main.py         # 应用入口、异常注册、静态目录挂载
│   ├── requirements.txt
│   └── .env.example        # 环境变量模板（复制为 .env 使用）
└── frontend/
    ├── src/
    │   ├── api/            # 按模块封装的请求函数
    │   ├── layouts/        # 后台整体布局（侧边菜单 + 顶栏）
    │   ├── router/         # 路由表与登录守卫
    │   ├── utils/          # axios 实例、token 存取
    │   └── views/          # Login / Register / Home / Profile / Password / User / Lab / Equipment
    └── vite.config.js
```

## 快速开始

### 1. 准备数据库

本地 MySQL 中新建一个库：

```sql
CREATE DATABASE lab_agent DEFAULT CHARACTER SET utf8mb4;
```

后端启动时会通过 `Base.metadata.create_all` 自动建表，无需手写 DDL。

### 2. 启动后端

```bash
cd backend
cp .env.example .env        # Windows: copy .env.example .env
# 编辑 .env，填入数据库密码与一个随机的 JWT_SECRET_KEY

python -m venv .venv
.venv\Scripts\activate      # macOS / Linux: source .venv/bin/activate
pip install -r requirements.txt

uvicorn app.main:app --reload
```

- 服务地址：http://127.0.0.1:8000
- 接口文档：http://127.0.0.1:8000/docs

### 3. 启动前端

```bash
cd frontend
npm install
npm run dev
```

打开 http://localhost:5173 ，`/api` 与 `/uploads` 已由 Vite 代理到 8000 端口。

## 环境变量

`backend/.env`（由 `.env.example` 复制，**不要提交到仓库**）：

| 变量 | 说明 | 示例 |
|---|---|---|
| `DATABASE_URL` | MySQL 连接串 | `mysql+pymysql://root:password@127.0.0.1:3306/lab_agent` |
| `JWT_SECRET_KEY` | 签名密钥，需足够长且随机 | `please-change-me` |
| `JWT_EXPIRE_HOURS` | token 有效期（小时） | `24` |
| `JWT_ALGORITHM` | 签名算法 | `HS256` |

## 接口一览

统一前缀 `/api`。

| 方法 | 路径 | 说明 | 权限 |
|---|---|---|---|
| POST | `/auth/register` | 注册 | 公开 |
| POST | `/auth/login` | 登录，返回 token | 公开 |
| GET | `/user/me` | 当前用户信息 | 登录用户 |
| PUT | `/user/me` | 修改当前用户信息 | 登录用户 |
| PUT | `/user/password` | 修改密码 | 登录用户 |
| GET | `/user/list` | 用户分页列表 | 管理员 |
| POST | `/user` | 新增用户 | 管理员 |
| PUT | `/user/{user_id}` | 修改用户 | 管理员 |
| DELETE | `/user/{user_id}` | 删除用户 | 管理员 |
| GET | `/lab/list` | 实验室分页列表 | 管理员 |
| POST | `/lab` | 新增实验室 | 管理员 |
| PUT | `/lab/{lab_id}` | 修改实验室 | 管理员 |
| DELETE | `/lab/{lab_id}` | 删除实验室 | 管理员 |
| GET | `/equipment/list` | 设备分页列表（可按实验室筛选） | 管理员 |
| POST | `/equipment` | 新增设备 | 管理员 |
| PUT | `/equipment/{equipment_id}` | 修改设备 | 管理员 |
| DELETE | `/equipment/{equipment_id}` | 删除设备 | 管理员 |
| POST | `/files/upload` | 上传图片 / 文档，返回访问地址 | 公开（尚未加鉴权） |

## 接口约定

**统一响应体**（`app/common/response.py`）：

```json
{ "code": 200, "message": "请求成功", "data": null }
```

分页数据：`data` 为 `{ "list": [], "total": 0 }`。

**异常处理**：

- 业务异常（如“实验室名称已存在”）返回 **HTTP 200 + 业务 `code`**，由前端拦截器统一提示
- token 失效 / 未登录返回 **HTTP 401**
- 参数校验失败返回 **HTTP 422**，固定消息“请求参数校验错误”

## 开发约定

- 分层：`api` 只做参数接收与调度，业务写在 `services`，`schemas` 负责出入参
- 所有模型继承 `app.database.Base`，字段用 `Mapped` / `mapped_column` 并写 `comment`
- 前端请求统一走 `src/utils/request.js`，页面里先判断 `res.code === 200` 再更新视图

## 待完善

- 预约模块（时段、冲突校验、审批流）
- 文件上传接口目前未校验登录态，任何人可调用
- 设备名称在**同一实验室内**唯一的重名校验与数据库唯一约束
- 删除实验室时校验其下是否仍有设备
- 列表分页参数边界处理（`page <= 0`、超大 `page_size`）
- 共享的实验室 / 设备浏览接口对普通学生开放（目前列表接口仅管理员可用）
