# 体检检查单分析小程序

快速识别体检报告中的异常指标，提供专业的健康建议。

## 项目概述

本项目是一个完整的体检报告分析小程序，采用前后端分离架构，通过OCR技术识别体检报告内容，使用AI分析异常指标并给出健康建议。

### 技术栈

**后端**
- FastAPI (Python 3.10+)
- 百度 OCR API
- 文心一言 AI API
- Uvicorn (ASGI)

**前端**
- uni-app (Vue 3)
- Vuex 4
- 微信小程序

## 项目结构

```
.
├── backend/               # 后端服务
│   ├── app/
│   │   ├── main.py       # FastAPI 主入口
│   │   ├── config.py     # 配置文件
│   │   ├── models/       # 数据模型
│   │   ├── routers/      # API 路由
│   │   ├── services/     # 业务逻辑
│   │   └── utils/        # 工具函数
│   ├── requirements.txt  # Python 依赖
│   └── README.md
│
├── frontend/             # 前端小程序
│   ├── pages/           # 页面
│   ├── store/           # Vuex 状态管理
│   ├── utils/           # 工具函数
│   ├── App.vue          # 应用入口
│   ├── main.js          # 主入口
│   └── README.md
│
└── .monkeycode/         # 项目文档
    └── specs/
        └── health-report-analyzer/
            ├── requirements.md   # 需求文档
            ├── design.md         # 技术设计
            └── tasklist.md       # 任务列表
```

## 快速开始

### 后端服务

1. 安装依赖：
```bash
cd backend
pip install -r requirements.txt
```

2. 配置环境变量：
```bash
cp .env.example .env
# 编辑 .env 文件，填入真实的 API 密钥
```

3. 启动服务：
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

4. 访问 API 文档：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 前端小程序

1. 安装依赖：
```bash
cd frontend
npm install
```

2. 配置后端 API 地址：
编辑 `utils/request.js`，修改 `BASE_URL`

3. 运行开发环境：
```bash
npm run dev:mp-weixin
```

4. 在微信开发者工具中导入项目

## 核心功能

### 用户端功能

1. **微信登录** - 一键登录，无需注册
2. **上传报告** - 支持图片和PDF格式
3. **OCR识别** - 自动识别体检报告内容
4. **AI分析** - 分析异常指标并给出建议
5. **历史记录** - 保存分析记录，方便对比
6. **数据隐私** - 本地存储为主，保护隐私

### 后端功能

1. **用户认证** - 微信登录接口
2. **文件处理** - 上传、验证、清理
3. **OCR识别** - 百度 OCR 集成
4. **指标解析** - 支持12种常见体检指标
5. **AI分析** - 文心一言集成
6. **完整流程** - 一站式分析接口

## API 接口

### 认证接口
- `POST /api/auth/wechat-login` - 微信登录

### 文件上传
- `POST /api/upload/report` - 上传体检报告

### OCR识别
- `POST /api/ocr/recognize` - OCR识别体检报告

### 指标解析
- `POST /api/analysis/parse` - 解析体检指标

### AI分析
- `POST /api/analysis/analyze` - AI分析异常指标

### 完整流程
- `POST /api/analysis/full-analysis` - 完整分析流程

## 支持的体检指标

当前系统支持识别以下12种常见体检指标：

**血常规**
- 血红蛋白
- 白细胞
- 血小板
- 红细胞

**生化指标**
- 血糖
- 总胆固醇
- 甘油三酯

**肾功能**
- 尿酸
- 肌酐
- 尿素氮

**肝功能**
- 谷丙转氨酶
- 谷草转氨酶

## 隐私保护

1. **本地存储优先** - 历史记录保存在本地设备
2. **服务器临时处理** - 文件处理完立即删除
3. **HTTPS加密传输** - 数据传输过程加密
4. **脱敏分享** - 分享时自动脱敏敏感信息

## 开发进度

### 已完成 ✅

- [x] 需求文档和技术设计
- [x] 后端项目搭建
- [x] 后端数据模型
- [x] 后端工具模块
- [x] 百度 OCR 服务集成
- [x] 指标解析服务
- [x] 文心一言 AI 服务集成
- [x] 后端 API 路由
- [x] 错误处理和中间件
- [x] 前端项目搭建
- [x] 前端页面开发
- [x] 前端工具模块
- [x] Vuex 状态管理
- [x] 微信登录功能
- [x] 文件上传功能
- [x] 分析结果展示
- [x] 历史记录管理

### 待开发 🚧

- [ ] 趋势图功能
- [ ] 体检提醒功能
- [ ] 分享和导出功能
- [ ] 单元测试
- [ ] 性能优化
- [ ] 部署上线

## 注意事项

1. **API 密钥** - 需要配置百度 OCR 和文心一言的 API 密钥
2. **Mock 模式** - 未配置密钥时自动使用 Mock 数据
3. **微信小程序 AppID** - 需要在 manifest.json 中配置
4. **文件大小限制** - 最大支持 10MB
5. **医疗建议** - 系统建议仅供参考，不能替代医生诊断

## 许可证

MIT License

## 联系方式

如有问题或建议，请提交 Issue 或 Pull Request。
