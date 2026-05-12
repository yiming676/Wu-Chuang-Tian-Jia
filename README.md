# 误闯天家

“误闯天家”是一个面向职场、人情往来和高压沟通场景的 AI 回复生成器。用户输入原始场景后，系统会评估风险、匹配历史案例，并生成三种不同力度的回复版本：稳妥版、山东版、高段位版。

项目由一个 FastAPI 后端和一个单页前端组成。后端同时提供 API 与前端静态页面，因此启动后只需要访问后端地址即可使用完整 Web 项目。

## 功能

- 输入沟通场景，自动判断目标与风险类型。
- 输出风险评分、风险原因、沟通策略和可直接复制的回复。
- 支持 Mock、本地或 OpenAI-compatible 模型服务。
- 前端包含书法标题、玻璃拟态面板、鼠标跟随列光背景。
- 一键启动脚本会自动处理依赖、端口冲突并打开浏览器。

## 目录结构

```txt
.
├── 误闯天家.bat
├── README.md
├── cases_1140.jsonl
├── mis_enter_heaven_backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── schemas.py
│   │   ├── data/
│   │   └── services/
│   ├── tests/
│   ├── requirements.txt
│   └── .env.example
└── mis_enter_heaven_frontend/
    ├── code.html
    ├── DESIGN.md
    └── screen.png
```

## 一键启动

Windows 下双击项目根目录的：

```bat
误闯天家.bat
```

脚本会自动完成以下动作：

- 切换到项目根目录。
- 创建 `mis_enter_heaven_backend\.venv`。
- 安装后端依赖。
- 首次启动时从 `.env.example` 复制 `.env`。
- 从 `8000` 开始寻找可用端口，端口被占用时自动改用下一个端口。
- 启动 FastAPI 后端，并由后端托管前端页面。
- 等待 `/health` 就绪后打开默认浏览器。
- 将运行日志写入 `run-logs/`。

## 手动启动

```powershell
cd F:\codex\Wu-Chuang-Tian-Jia\mis_enter_heaven_backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

打开：

```txt
http://127.0.0.1:8000/
```

接口文档：

```txt
http://127.0.0.1:8000/docs
```

## 模型配置

默认使用 `mock`，不需要 API Key：

```env
LLM_PROVIDER=mock
```

如需使用真实模型，在 `mis_enter_heaven_backend/.env` 中设置对应 provider 和 key。支持：

- `openai`
- `deepseek`
- `qwen`
- `kimi`
- `zhipu`
- `siliconflow`
- `openrouter`
- `custom_openai_compatible`

示例：

```env
LLM_PROVIDER=deepseek
DEEPSEEK_API_KEY=your-api-key
DEEPSEEK_BASE_URL=https://api.deepseek.com
DEEPSEEK_FLASH_MODEL=deepseek-chat
DEEPSEEK_PRO_MODEL=deepseek-reasoner
```

## API

- `GET /`：返回前端页面。
- `GET /assets/...`：前端静态资源，例如 `/assets/screen.png`。
- `GET /api/info`：项目和默认模型信息。
- `GET /health`：服务健康检查。
- `GET /models`：可用 provider 和模型层级。
- `GET /stats`：本地案例库统计。
- `POST /search_cases`：按输入检索相似案例。
- `POST /generate`：生成回复。

`POST /generate` 示例：

```json
{
  "text": "领导让我周末加班，但我已经约了家人，怎么拒绝？",
  "scene": "职场",
  "target": "领导",
  "goal": "委婉拒绝",
  "situation": "希望不伤关系",
  "top_k": 5,
  "provider": "mock",
  "model_tier": "flash",
  "model": null
}
```

## 测试

```powershell
cd F:\codex\Wu-Chuang-Tian-Jia\mis_enter_heaven_backend
.\.venv\Scripts\python.exe -m py_compile app\main.py app\schemas.py app\config.py app\services\llm_client.py
.\.venv\Scripts\python.exe -m pytest -q
```

## 常见问题

- 浏览器没有自动打开：手动打开脚本输出的地址，例如 `http://127.0.0.1:8000/`。
- 端口 8000 被占用：脚本会自动尝试 8001、8002 等后续端口。
- 真实模型不可用：确认 `.env` 中的 provider、API Key、base URL 和模型名正确。
- 依赖安装失败：检查网络或 Python/pip 环境。
- PowerShell 提示脚本执行策略：优先使用 `误闯天家.bat`，不要直接运行 `.ps1`。

## GitHub

目标仓库：

```txt
git@github.com:yiming676/Wu-Chuang-Tian-Jia.git
```

本项目不会提交 `.env`、虚拟环境、缓存和运行日志。

made by wyc
