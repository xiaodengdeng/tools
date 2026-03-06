# Health Report Analyzer Backend

体检检查单分析小程序后端服务

## 技术栈

- FastAPI
- Python 3.10+
- 百度OCR API
- 文心一言 API

## 安装依赖

```bash
pip install -r requirements.txt
```

## 配置环境变量

复制 `.env.example` 为 `.env`，并填入真实的API密钥：

```bash
cp .env.example .env
```

## 运行服务

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## API文档

启动服务后访问：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API接口

### 1. 用户认证

**POST /api/auth/wechat-login**
- 微信登录接口

### 2. 文件上传

**POST /api/upload/report**
- 上传体检报告文件

### 3. OCR识别

**POST /api/ocr/recognize**
- OCR识别体检报告

### 4. 指标解析

**POST /api/analysis/parse**
- 解析体检指标

### 5. AI分析

**POST /api/analysis/analyze**
- AI分析异常指标

### 6. 完整分析流程

**POST /api/analysis/full-analysis**
- 完整分析流程（上传 -> OCR -> 解析 -> AI分析）

## 开发模式

如果未配置API密钥，系统会自动使用Mock模式进行测试。
