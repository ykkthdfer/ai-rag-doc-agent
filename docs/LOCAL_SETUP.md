# 🚀 保姆级本地运行指南

---

## 📋 前置准备

### 1.1 环境要求

| 软件 | 版本要求 | 下载地址 |
|------|----------|----------|
| Python | 3.10 - 3.12 | https://www.python.org/downloads/ |
| Git | 2.x 以上 | https://git-scm.com/downloads |
| Docker（可选） | 20.x 以上 | https://www.docker.com/products/docker-desktop |

### 1.2 验证环境安装

打开命令行工具（Windows 用 PowerShell 或 CMD，Mac/Linux 用 Terminal），依次运行以下命令：

```bash
# 检查 Python 版本（应显示 3.10.x 或更高）
python --version

# 检查 Git 版本（应显示 2.x.x）
git --version

# 检查 Docker 版本（如果已安装）
docker --version
```

**预期输出示例：**
```
Python 3.11.5
git version 2.42.0.windows.1
Docker version 24.0.5, build ced0996
```

> ⚠️ 如果 `python --version` 不识别，尝试 `python3 --version`

---

## 📥 2. 获取项目代码

### 2.1 克隆项目（如果你已有项目代码可跳过）

```bash
# 进入你希望存放项目的目录
cd D:\projects

# 克隆项目（替换为你的仓库地址）
git clone https://gitee.com/your-username/ai-rag-doc-agent.git

# 进入项目目录
cd ai-rag-doc-agent
```

### 2.2 查看项目结构

```bash
# 查看项目文件结构
tree /F  # Windows
# 或
ls -R    # Mac/Linux
```

**预期项目结构：**
```
ai-rag-doc-agent/
├── api/                          # FastAPI 应用
│   ├── main.py                   # 应用入口
│   ├── middleware/               # 中间件
│   └── routes/                   # 路由模块
├── config/                       # 配置模块
├── preprocessing/                # 文档预处理模块
├── rag/                          # RAG 问答模块
├── agent/                        # Agent 审核模块
├── streamlit_app/                # Streamlit 前端
├── docs/                         # 文档目录
│   ├── LOCAL_SETUP.md           # 本文件
│   └── REQUIREMENTS.md          # 需求文档
├── .env.example                 # 环境变量示例
├── .gitignore                   # Git 忽略配置
├── requirements.txt             # Python 依赖
├── pyproject.toml               # Python 项目配置
├── Dockerfile                   # Docker 配置
├── docker-compose.yml           # Docker 编排
└── README.md                    # 项目说明
```

---

## 🔧 3. 配置 Python 虚拟环境

### 3.1 创建虚拟环境（强烈推荐）

```bash
# 在项目根目录下执行
# Windows PowerShell/CMD
python -m venv venv

# Mac/Linux
python3 -m venv venv
```

### 3.2 激活虚拟环境

```bash
# Windows PowerShell
.\venv\Scripts\Activate.ps1

# Windows CMD
.\venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

**激活成功后，命令行前面会显示 `(venv)`：**
```
(venv) D:\projects\ai-rag-doc-agent>
```

### 3.3 升级 pip

```bash
python -m pip install --upgrade pip
```

---

## 📦 4. 安装项目依赖

### 4.1 安装 Python 依赖包

```bash
# 在项目根目录下执行
pip install -r requirements.txt
```

**预期输出（部分）：**
```
Collecting fastapi==0.104.1
  Downloading fastapi-0.104.1-py3-none-any.whl (92 kB)
Collecting langchain==0.0.350
  Downloading langchain-0.0.350-py3-none-any.whl (803 kB)
Collecting chromadb==0.4.18
  Downloading chromadb-0.4.18-py3-none-any.whl (418 kB)
...
Successfully installed fastapi-0.104.1 langchain-0.0.350 chromadb-0.4.18 ...
```

### 4.2 验证依赖安装

```bash
# 验证 FastAPI 是否安装成功
python -c "import fastapi; print(fastapi.__version__)"

# 验证 LangChain 是否安装成功
python -c "import langchain; print(langchain.__version__)"
```

**预期输出：**
```
0.104.1
0.0.350
```

---

## 🔑 5. 配置环境变量

### 5.1 复制环境变量示例文件

```bash
# Windows PowerShell
Copy-Item .env.example .env

# Windows CMD
copy .env.example .env

# Mac/Linux
cp .env.example .env
```

### 5.2 编辑 .env 文件

用文本编辑器打开 `.env` 文件，内容如下：

```env
# 大模型 API 配置（二选一）

# 方案 1：智谱 AI（推荐，国内访问快，有免费额度）
LLM_PROVIDER=zhipu
ZHIPU_API_KEY=你的智谱 AI API 密钥
ZHIPU_MODEL=chatglm_pro

# 方案 2：OpenAI（需自行解决网络问题）
# LLM_PROVIDER=openai
# OPENAI_API_KEY=你的 OpenAI API 密钥
# OPENAI_MODEL=gpt-3.5-turbo

# 向量模型配置
EMBEDDING_MODEL=text-embedding-ada-002

# 应用配置
APP_HOST=127.0.0.1
APP_PORT=8000
DEBUG=True

# Chroma 向量库配置
CHROMA_PERSIST_DIR=./chroma_db
```

### 5.3 获取智谱 AI API 密钥

1. 访问 https://open.bigmodel.cn/
2. 注册/登录账号
3. 进入「控制台」→「API 密钥管理」
4. 点击「创建 API 密钥」
5. 复制生成的密钥，粘贴到 `.env` 文件的 `ZHIPU_API_KEY=` 后面

> 💡 新注册账号有免费额度，足够 MVP 开发测试使用

---

## 🗄️ 6. 初始化向量数据库

### 6.1 创建数据存储目录

```bash
# 创建 Chroma 向量数据库存储目录
mkdir chroma_db

# 创建临时文件目录（用于存储上传的文档）
mkdir temp_uploads
```

### 6.2 测试 Chroma 连接

创建一个测试文件 `test_chroma.py`：

```python
import chromadb
from chromadb.config import Settings

# 创建客户端（持久化模式）
client = chromadb.Client(Settings(
    persist_directory="./chroma_db",
    anonymized_telemetry=False
))

# 创建测试集合
collection = client.create_collection(name="test_collection")

# 添加测试数据
collection.add(
    documents=["这是一个测试文档"],
    metadatas=[{"source": "test"}],
    ids=["test_id"]
)

# 查询测试
results = collection.query(
    query_texts=["测试"],
    n_results=1
)

print("✅ Chroma 测试成功！")
print(f"查询结果：{results['documents']}")
```

运行测试：

```bash
python test_chroma.py
```

**预期输出：**
```
✅ Chroma 测试成功！
查询结果：[['这是一个测试文档']]
```

---

## 🌐 7. 启动开发服务器

### 7.1 启动 FastAPI 后端

```bash
# 方式 1：使用 uvicorn 直接启动
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000

# 方式 2：如果项目提供了启动脚本
python -m api.main
```

**预期输出：**
```
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

### 7.2 访问 API 文档

打开浏览器，访问：

- **Swagger UI**：http://127.0.0.1:8000/docs
- **ReDoc**：http://127.0.0.1:8000/redoc
- **健康检查接口**：http://127.0.0.1:8000/health

**预期看到：**
- Swagger UI 页面显示所有可用 API 接口
- 健康检查接口返回 `{"status": "healthy"}`

---

## 🖥️ 8. 启动前端界面（如已开发）

### 8.1 启动 Streamlit 前端

```bash
# 打开新的命令行窗口，激活虚拟环境后执行
streamlit run streamlit_app/app.py --server.port 8501
```

**预期输出：**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

### 8.2 访问前端页面

打开浏览器，访问：http://localhost:8501

**预期看到：**
- 文件上传区域
- 问答输入框
- 合同审核按钮
- 历史记录显示区域

---

## 🐳 9. 使用 Docker 部署（可选）

### 9.1 构建 Docker 镜像

```bash
# 构建镜像
docker build -t ai-rag-doc-agent:latest .

# 查看构建的镜像
docker images | grep ai-rag-doc-agent
```

**预期输出：**
```
ai-rag-doc-agent    latest    abc123def456    2 days ago    1.2GB
```

### 9.2 启动 Docker 容器

```bash
# 使用 docker-compose 一键启动
docker-compose up -d

# 查看运行状态
docker-compose ps
```

**预期输出：**
```
NAME                    STATUS          PORTS
ai-rag-doc-agent        Up 10 seconds   0.0.0.0:8000->8000/tcp
```

### 9.3 访问服务

- **后端 API**：http://localhost:8000/docs
- **前端界面**：http://localhost:8501

### 9.4 停止服务

```bash
# 停止所有容器
docker-compose down

# 停止并删除数据卷（谨慎使用）
docker-compose down -v
```

---

## 🔍 10. 常见问题排查

### 问题 1：pip 安装依赖失败

**错误信息：**
```
ERROR: Could not find a version that satisfies the requirement xxx
```

**解决方案：**
```bash
# 升级 pip
python -m pip install --upgrade pip

# 使用国内镜像
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 问题 2：端口被占用

**错误信息：**
```
OSError: [Errno 48] Address already in use
```

**解决方案：**
```bash
# Windows：查找占用端口的进程
netstat -ano | findstr :8000
# 杀死进程（替换 PID）
taskkill /PID 12345 /F

# Mac/Linux：查找占用端口的进程
lsof -i :8000
# 杀死进程
kill -9 12345
```

### 问题 3：智谱 AI API 密钥无效

**错误信息：**
```
AuthenticationError: Invalid API key
```

**解决方案：**
1. 检查 `.env` 文件中 `ZHIPU_API_KEY` 是否正确复制（无多余空格）
2. 登录智谱 AI 控制台，确认 API 密钥状态正常
3. 确认账号有可用额度

### 问题 4：Chroma 数据库初始化失败

**错误信息：**
```
chromadb.errors.ChromaError: Failed to persist collection
```

**解决方案：**
```bash
# 删除 Chroma 数据目录，重新初始化
rm -rf chroma_db
mkdir chroma_db

# 重新启动应用
```

### 问题 5：虚拟环境激活失败

**Windows PowerShell 错误：**
```
无法加载文件，因为在此系统上禁止运行脚本
```

**解决方案：**
```powershell
# 以管理员身份运行 PowerShell，执行：
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# 然后重新激活虚拟环境
.\venv\Scripts\Activate.ps1
```

---

## ✅ 11. 验证清单

运行以下检查清单，确保所有组件正常工作：

```bash
# 1. 检查 Python 版本
python --version  # 应显示 3.10+

# 2. 检查虚拟环境是否激活
# 命令行前面应显示 (venv)

# 3. 检查依赖是否安装
python -c "import fastapi, langchain, chromadb; print('✅ 所有依赖已安装')"

# 4. 检查环境变量是否配置
python -c "import os; print('✅ API 密钥已配置' if os.getenv('ZHIPU_API_KEY') else '❌ 请配置 API 密钥')"

# 5. 检查 Chroma 数据库是否可连接
python test_chroma.py  # 应显示测试成功

# 6. 启动后端服务并访问 http://127.0.0.1:8000/health
# 应返回 {"status": "healthy"}

# 7. 启动前端服务并访问 http://localhost:8501
# 应看到完整的前端界面
```

---

## 📚 12. 下一步

完成本地环境配置后，你可以：

1. **阅读需求文档**：[docs/REQUIREMENTS.md](./REQUIREMENTS.md) - 了解完整功能需求
2. **查看项目 README**：[README.md](../README.md) - 了解项目整体设计
3. **开始开发**：按照开发里程碑逐步实现各个模块
4. **测试功能**：上传测试文档，验证问答与审核功能

---

## 💬 获取帮助

如果遇到问题：

1. 查看本文档的「常见问题排查」章节
2. 检查项目 GitHub Issues
3. 在开发者社区提问（附上错误信息与已尝试的解决方案）

---
