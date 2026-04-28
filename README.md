# 基于 RAG+Agent 的智能文档问答

## 🚀 快速开始

### 5 分钟快速体验

```bash
# 1. 创建并激活虚拟环境
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows PowerShell
# source venv/bin/activate   # Mac/Linux

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置环境变量
copy .env.example .env  # Windows
# cp .env.example .env  # Mac/Linux
# 编辑 .env 文件，填入智谱 AI API 密钥

# 4. 启动 FastAPI 后端
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000

# 5. 访问 API 文档
# 浏览器打开：http://127.0.0.1:8000/docs
```

### Docker 一键部署

```bash
# 配置 .env 文件后执行
docker-compose up -d
```

> 💡 **详细环境配置请查看**：[docs/LOCAL_SETUP.md](docs/LOCAL_SETUP.md)

---

## 📖 项目概述

### 1. 项目名称（简历直接用）

**基于 RAG+Agent 的智能文档问答**

### 2. 核心技术栈（严格匹配学习步骤，无超纲内容）

| 能力模块 | 技术选型（入门友好 + 招聘高频） | 对应指南学习阶段 |
|----------|--------------------------------|------------------|
| 基础开发 | Python 3.10+、Git 版本管理、HTTP/RESTful接口、JSON 数据处理 | 第一步 基础开发能力 |
| AI 核心框架 | LangChain、Prompt 工程、RAG 全流程 | 第一步 + 第二步 AI 核心概念 + 框架应用 |
| 后端服务 | FastAPI（优先，招聘热度远高于 Flask） | 第二步 常用开发工具 |
| 数据存储 | Chroma（MVP 轻量首选，内存模式） | 第二步 进阶技能 |
| 工程化部署 | Docker、docker-compose 一键部署 | 第二步 容器技术 |
| 前端交互 | Streamlit（零前端基础，1 小时搭完可演示页面） | 全流程闭环 |
| 模型适配 | 智谱 AI（免费额度、无需翻墙） | 全流程适配 |

### 3. 核心功能亮点

#### 3.1 文档预处理模块
- ✅ 支持 PDF/Word/TXT 格式文档上传
- ✅ 文本清洗、语义分块、向量化存储
- ✅ 对应基础 Python 开发能力

#### 3.2 RAG 智能问答核心模块
- ✅ 实现「文档向量化→向量检索→上下文拼接→Prompt 优化→大模型生成」全流程
- ✅ 解决文档问答、关键信息提取需求
- ✅ 对应 RAG 核心概念与框架应用能力

#### 3.3 工程化服务模块
- ✅ FastAPI 标准化 RESTful API 接口封装
- ✅ 完善的接口异常处理与错误码机制
- ✅ Docker 容器化一键部署
- ✅ Git 全流程版本管理
- ✅ 对应工程化开发能力

---

## 📦 功能需求

### 完整功能列表

| 模块 | 功能点 | 优先级 | 状态 |
|------|--------|--------|------|
| 文档预处理 | PDF/Word/TXT格式支持 | P0 | ✅ 已完成 |
| 文档预处理 | 文本清洗与语义分块 | P0 | ✅ 已完成 |
| 文档预处理 | Chroma 内存向量化处理 | P0 | ✅ 已完成 |
| RAG 问答 | 向量检索与上下文拼接 | P0 | ✅ 已完成 |
| RAG 问答 | Prompt 优化与大模型生成 | P0 | ✅ 已完成 |
| RAG 问答 | 答案溯源标注 | P1 | ✅ 已完成 |
| Agent 审核 | 风险条款识别（提示词+规则） | P0 | ✅ 已完成 |
| Agent 审核 | 合规性校验 | P0 | ✅ 已完成 |
| Agent 审核 | 审核报告生成 | P1 | ✅ 已完成 |
| 工程化 | RESTful API 封装 | P0 | ✅ 已完成 |
| 工程化 | Docker 一键部署 | P0 | ✅ 已完成 |
| 工程化 | 接口异常处理 | P0 | ✅ 已完成 |
| 前端 | Streamlit 交互界面 | P0 | ✅ 已完成 |

> 📋 **详细需求文档**：[docs/REQUIREMENTS.md](docs/REQUIREMENTS.md)

---

## 🏗️ 技术架构

### 系统架构图

```
┌─────────────────────────────────────────────────────────┐
│                    前端交互层                            │
│              Streamlit Web UI                            │
└─────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────┐
│                    API 服务层                            │
│                  FastAPI RESTful API                     │
│   ┌──────────┬──────────┬──────────┬──────────────┐    │
│   │ 文档上传 │  问答接口 │ 审核接口 │  管理接口    │    │
│   └──────────┴──────────┴──────────┴──────────────┘    │
└─────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────┐
│                   AI 核心层                              │
│  ┌─────────────────────┬─────────────────────────────┐ │
│  │   RAG 问答引擎      │    Agent 审核引擎           │ │
│  │  - 文档向量化       │    - 提示词+规则方式         │ │
│  │  - 向量检索         │    - 风险识别               │ │
│  │  - 上下文拼接       │    - 合规校验               │ │
│  │  - Prompt 优化      │    - 审核报告生成           │ │
│  │  - 大模型生成       │                             │ │
│  └─────────────────────┴─────────────────────────────┘ │
└─────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────┐
│                   数据存储层                            │
│  ┌──────────────┬──────────────┬──────────────────┐    │
│  │ Chroma 内存库│  文件存储    │   配置存储       │    │
│  │ (文档向量)   │  (原始文档)  │   (.env)         │    │
│  └──────────────┴──────────────┴──────────────────┘    │
└─────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────┐
│                   外部服务层                            │
│  ┌──────────────┬──────────────┬──────────────────┐    │
│  │  智谱 AI API │  OpenAI API  │  开源模型本地    │    │
│  │  (优先选用)  │  (兼容支持)  │  部署 (可替换)   │    │
│  └──────────────┴──────────────┴──────────────────┘    │
└─────────────────────────────────────────────────────────┘
```

### 技术选型说明

| 技术组件 | 选型方案 | 选型理由 |
|----------|----------|----------|
| 编程语言 | Python 3.10+ | AI 生态最完善，学习曲线平缓，招聘需求最高 |
| Web 框架 | FastAPI | 招聘热度远高于 Flask，异步性能优秀，自动生成接口文档 |
| AI 框架 | LangChain | 行业标准，RAG/Agent 实现最成熟，学习资源丰富 |
| 向量数据库 | Chroma（内存模式） | MVP 轻量首选，无需持久化，优先验证功能 |
| 前端交互 | Streamlit | 零前端基础，1 小时搭完可演示页面，适合 MVP 快速验证 |
| 大模型 API | 智谱 AI | 国内 API，免费额度，无需翻墙，响应速度快 |
| 容器化 | Docker (python:3.10-slim) | 一键部署，环境隔离，适配多环境迁移 |

---

## 🛠️ 本地运行

### 环境要求

| 软件 | 版本要求 | 下载地址 |
|------|----------|----------|
| Python | 3.10 - 3.12 | https://www.python.org/downloads/ |
| Git | 2.x 以上 | https://git-scm.com/downloads |
| Docker（可选） | 20.x 以上 | https://www.docker.com/products/docker-desktop |

### 快速配置步骤

#### 1. 安装依赖

```bash
# 创建并激活虚拟环境
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows PowerShell

# 安装 Python 依赖
pip install -r requirements.txt
```

#### 2. 配置环境变量

```bash
# 复制环境变量示例文件
copy .env.example .env  # Windows
# cp .env.example .env  # Mac/Linux

# 编辑 .env 文件，填入智谱 AI API 密钥
```

#### 3. 获取智谱 AI API 密钥

1. 访问 https://open.bigmodel.cn/
2. 注册/登录账号
3. 进入「控制台」→「API 密钥管理」
4. 点击「创建 API 密钥」
5. 复制密钥到 `.env` 文件

#### 4. 启动服务

```bash
# 启动 FastAPI 后端
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000

# 启动 Streamlit 前端（新窗口）
streamlit run streamlit_app/app.py --server.port 8501
```

#### 5. 访问服务

- **后端 API 文档**：http://127.0.0.1:8000/docs
- **前端界面**：http://localhost:8501

> 📚 **完整配置指南**：[docs/LOCAL_SETUP.md](docs/LOCAL_SETUP.md) - 包含 Docker 部署、常见问题排查等

---

## 📂 项目结构

```
ai-rag-doc-agent/
├── api/                          # FastAPI 应用
│   ├── main.py                   # 应用入口
│   ├── middleware/               # 中间件
│   │   └── error_handler.py      # 错误处理
│   └── routes/                   # 路由模块
│       ├── documents.py          # 文档管理
│       ├── chat.py               # 智能问答
├── config/                       # 配置模块
│   ├── settings.py               # 配置管理
│   └── logging_config.py         # 日志配置
├── preprocessing/                # 文档预处理模块
│   ├── parser.py                 # 文档解析器
│   ├── cleaner.py                # 文本清洗
│   ├── chunker.py                # 语义分块
│   └── vectorizer.py             # 向量化存储
├── rag/                          # RAG 问答模块
│   ├── retriever.py              # 向量检索
│   ├── context_builder.py        # 上下文拼接
│   ├── prompt_templates.py       # Prompt 模板
│   ├── llm_client.py             # 大模型客户端
│   └── engine.py                 # RAG 引擎
├── agent/                        # Agent 审核模块
│   ├── risk_detector.py          # 风险识别
│   ├── compliance_checker.py     # 合规校验
│   └── report_generator.py       # 报告生成
├── streamlit_app/                # Streamlit 前端
│   ├── app.py                    # 主应用入口
│   └── pages/                    # 页面模块
│       ├── documents.py          # 文档管理页
│       ├── chat.py               # 问答页
│       └── review.py             # 审核页
├── docs/                         # 文档目录
│   ├── REQUIREMENTS.md           # 需求文档
│   └── LOCAL_SETUP.md            # 本地运行指南
├── .env.example                  # 环境变量示例
├── .gitignore                    # Git 忽略配置
├── requirements.txt              # 核心依赖
├── pyproject.toml                # Python 项目配置
├── Dockerfile                    # Docker 配置
├── docker-compose.yml            # Docker 编排
├── README.md                     # 项目说明
└── docs/                         # 文档目录
```

---

## 📂 文档导航

| 文档 | 说明 | 链接 |
|------|------|------|
| 需求文档 | 完整功能需求、技术架构、验收标准 | [docs/REQUIREMENTS.md](docs/REQUIREMENTS.md) |
| 本地运行指南 | 保姆级环境配置、部署教程、常见问题 | [docs/LOCAL_SETUP.md](docs/LOCAL_SETUP.md) |
| API 文档 | Swagger 自动生成的接口文档 | http://localhost:8000/docs |

---

## 📝 附录

### 术语表

| 术语 | 英文 | 解释 |
|------|------|------|
| RAG | Retrieval-Augmented Generation | 检索增强生成，结合检索与生成的 AI 技术 |
| Agent | Agent | 能够自主规划与调用工具的智能体 |
| Embedding | Embedding | 将文本转换为向量的过程 |
| Chroma | Chroma | 轻量级向量数据库 |
| FastAPI | FastAPI | 现代高性能 Python Web 框架 |
| Streamlit | Streamlit | 快速构建数据应用的 Python 库 |

### 参考资料

1. [LangChain 官方文档](https://python.langchain.com/)
2. [FastAPI 官方文档](https://fastapi.tiangolo.com/)
3. [Chroma 官方文档](https://docs.trychroma.com/)
4. [Streamlit 官方文档](https://docs.streamlit.io/)
5. [智谱 AI API 文档](https://open.bigmodel.cn/)

---

## 💬 获取帮助

- 📖 查看 [本地运行指南](docs/LOCAL_SETUP.md) 解决环境配置问题
- 📋 查看 [需求文档](docs/REQUIREMENTS.md) 了解完整功能设计
- 🐛 提交 Issue 报告问题

<div align="center">

**如果这个项目对你有帮助，请给一个 ⭐️ Star 支持！**

[需求文档](docs/REQUIREMENTS.md) | [本地运行指南](docs/LOCAL_SETUP.md)

</div>
