# InCard - 万物皆卡片

基于卡片的对象存储和展示系统，任何对象都可以存储为卡片并进行可视化。

## 功能特性

- **卡片式存储**：将任何对象存储为卡片，包含：
  - 单张图片（卡片正面）
  - 丰富的信息（由标签定义）
  - 多标签分类

- **灵活标签系统**：标签定义卡片的信息结构：
  - 每个标签有可配置的信息字段
  - 卡片继承所有标签的信息字段（取并集）

- **精美设计**：黑白水墨风格，游戏化 UI：
  - 模块化和组织化的样式系统
  - 主题化架构，便于未来扩展

## 技术栈

### 后端
- **FastAPI** - 现代 Python Web 框架
- **PostgreSQL** - 关系型数据库
- **MinIO** - S3 兼容对象存储
- **SQLAlchemy** - 异步 ORM
- **Alembic** - 数据库迁移

### 前端
- **React 19** - UI 框架
- **TypeScript** - 类型安全
- **Vite** - 构建工具
- **CSS Modules** - 作用域样式

## 项目结构

```
incard/
├── backend/                 # FastAPI 后端
│   ├── app/
│   │   ├── api/            # API 端点
│   │   ├── models/         # 数据库模型
│   │   ├── schemas/        # Pydantic 数据结构
│   │   ├── services/       # 业务逻辑
│   │   ├── storage.py      # MinIO 客户端
│   │   ├── config.py       # 配置
│   │   ├── database.py     # 数据库会话
│   │   └── main.py         # FastAPI 应用
│   ├── alembic/             # 数据库迁移
│   ├── requirements.txt     # Python 依赖
│   └── run.py              # 入口文件
│
└── frontend/               # React 前端
    ├── src/
    │   ├── api/           # API 客户端
    │   ├── components/    # React 组件
    │   ├── pages/         # 页面组件
    │   ├── theme/         # 设计令牌和主题
    │   ├── App.tsx        # 主应用
    │   └── main.tsx       # 入口
    ├── package.json        # Node 依赖
    └── vite.config.ts     # Vite 配置
```

## 快速开始

### 前置条件

- [PostgreSQL 17](https://www.enterprisedb.com/downloads/postgres-postgresql-downloads)
- [MinIO](https://min.io/download#windows)（可选）
- [Python 3.14+](https://www.python.org/downloads/)
- [Node.js 20+](https://nodejs.org/)

### 后端设置

```bash
cd backend

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
copy .env.example .env
# 编辑 .env 文件设置数据库密码等

# 初始化数据库
python init_db.py

# 启动后端服务器
python run.py
```

后端 API 运行在 `http://127.0.0.1:9999`

### 前端设置

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端运行在 `http://127.0.0.1:3399`

### MinIO 设置（可选）

如果使用 MinIO 进行对象存储：

```bash
# 启动 MinIO 服务器（Windows）
minio.exe server C:\minio_data --console-address ":9001"
```

MinIO 控制台：`http://127.0.0.1:9001`
凭据：`minioadmin` / `minioadmin`

---

### 访服务

| 服务 | 地址 |
|------|------|
| 前端应用 | http://127.0.0.1:3399 |
| 后端 API | http://127.0.0.1:9999 |
| API 文档 | http://127.0.0.1:9999/docs |
| MinIO 控制台 | http://127.0.0.1:9001（如使用 MinIO）|

## 使用说明

### 创建标签

标签定义卡片的信息结构：

```json
{
  "name": "武器",
  "color": "#000000",
    "description": "游戏武器物品",
  "schema": {
    "damage": "number",
    "rarity": "string",
    "durability": "number"
  }
}
```

### 创建卡片

卡片必须包含图片，可以包含标签：

```json
{
  "title": "誓约胜利之剑",
  "description": "传说级武器",
  "image_data": "base64...",
  "tag_ids": [1],
  "information": {
    "damage": 100,
    "rarity": "传说",
    "durability": 1000
  }
}
```

## API 端点

### 卡片
- `POST /api/v1/cards` - 创建卡片
- `GET /api/v1/cards` - 列出卡片（支持分页和过滤）
- `GET /api/v1/cards/{id}` - 获取卡片
- `PUT /api/v1/cards/{id}` - 更新卡片
- `DELETE /api/v1/cards/{id}` - 删除卡片

### 标签
- `POST /api/v1/tags` - 创建标签
- `GET /api/v1/tags` - 列出标签
- `GET /api/v1/tags/{id}` - 获取标签
- `PUT /api/v1/tags/{id}` - 更新标签
- `DELETE /api/v1/tags/{id}` - 删除标签

## 主题系统

样式系统模块化和组织化，便于主题切换：

- **设计令牌**：核心设计常量
- **变量**：全局主题变量
- **组件样式**：每个组件的作用域 CSS

当前主题：**黑白水墨风格**

添加新主题：
1. 在 `theme/themes/` 中创建新令牌文件
2. 更新主题提供程序以切换令牌集

## 常见问题

### PostgreSQL 连接失败
1. 确保 PostgreSQL 服务正在运行
2. 检查端口 5432 是否被占用
3. 验证 [backend/.env](backend/.env) 中的数据库配置

### MinIO 连接失败
1. 确保 MinIO 正在运行
2. 检查端口 9000 和 9001 是否可用
3. 首次运行会自动创建 `incard` bucket

### 前端编译错误
```bash
cd frontend
rm -rf node_modules
npm install
```

### 数据库重置
```bash
cd backend
# 删除并重建所有表
python init_db.py
```

## 许可证

MIT
