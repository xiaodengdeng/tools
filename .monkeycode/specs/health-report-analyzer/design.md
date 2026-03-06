# 体检检查单分析小程序技术设计文档

功能名称：health-report-analyzer
更新日期：2026-03-06

## 描述

本文档描述了体检检查单分析小程序的技术架构和实现方案。该系统采用前后端分离架构，前端使用uni-app开发微信小程序，后端使用Python FastAPI提供服务，通过百度OCR识别体检报告内容，使用文心一言AI分析异常指标，并提供健康建议。系统采用本地存储为主的策略，最大程度保护用户隐私。

## 架构

### 系统架构图

```mermaid
graph TB
    subgraph "微信小程序端"
        A[用户界面] --> B[uni-app框架]
        B --> C[本地存储]
        B --> D[微信API]
    end
    
    subgraph "后端服务"
        E[FastAPI网关] --> F[文件处理模块]
        E --> G[OCR服务集成]
        E --> H[AI分析服务]
        F --> I[临时文件存储]
    end
    
    subgraph "第三方服务"
        J[百度OCR API]
        K[文心一言 API]
    end
    
    A -->|上传文件| E
    E -->|调用OCR| J
    E -->|调用AI| K
    E -->|返回结果| A
    D -->|用户认证| L[微信服务器]
```

### 技术栈选型

#### 前端技术栈
- **框架**: uni-app (Vue 3 + TypeScript)
- **UI组件库**: uView UI
- **状态管理**: Vuex 4
- **本地存储**: uni.setStorage / uni.getStorage
- **网络请求**: uni.request

#### 后端技术栈
- **框架**: FastAPI (Python 3.10+)
- **OCR服务**: 百度OCR API (通用文字识别 + 表格识别)
- **AI服务**: 文心一言 API (ERNIE-Bot)
- **文件处理**: Pillow, PyPDF2
- **服务器**: Uvicorn (ASGI)

#### 部署方案
- **前端**: 微信小程序平台
- **后端**: 云服务器 (推荐: 阿里云ECS / 腾讯云CVM)
- **HTTPS**: Let's Encrypt SSL证书

## 组件和接口

### 前端组件结构

```
pages/
├── index/                 # 首页
│   └── index.vue
├── upload/                # 上传页面
│   └── upload.vue
├── analysis/              # 分析结果页面
│   └── analysis.vue
├── history/               # 历史记录页面
│   └── history.vue
├── detail/                # 历史详情页面
│   └── detail.vue
├── settings/              # 设置页面
│   └── settings.vue
└── help/                  # 帮助页面
    └── help.vue

components/
├── upload-card/           # 上传卡片组件
├── indicator-item/        # 指标项组件
├── indicator-detail/      # 指标详情组件
├── trend-chart/           # 趋势图组件
└── loading/               # 加载组件

store/
├── index.ts               # Vuex主文件
├── modules/
│   ├── user.ts            # 用户状态
│   ├── report.ts          # 报告状态
│   └── settings.ts        # 设置状态

utils/
├── request.ts             # 网络请求封装
├── storage.ts             # 本地存储封装
├── auth.ts                # 微信认证
└── crypto.ts              # 加密工具
```

### 后端模块结构

```
app/
├── main.py                # FastAPI主入口
├── config.py              # 配置文件
├── dependencies.py        # 依赖注入
├── routers/
│   ├── auth.py            # 认证路由
│   ├── upload.py          # 上传路由
│   ├── ocr.py             # OCR路由
│   └── analysis.py        # 分析路由
├── services/
│   ├── baidu_ocr.py       # 百度OCR服务
│   ├── wenxin_ai.py       # 文心一言服务
│   ├── parser.py          # 指标解析服务
│   └── analyzer.py        # 指标分析服务
├── models/
│   ├── report.py          # 报告模型
│   ├── indicator.py       # 指标模型
│   └── analysis.py        # 分析结果模型
└── utils/
    ├── file_handler.py    # 文件处理工具
    ├── validator.py       # 数据验证工具
    └── logger.py          # 日志工具
```

### API接口设计

#### 1. 用户认证接口

**POST /api/auth/wechat-login**
- 功能：微信登录
- 请求参数：
  ```json
  {
    "code": "string"  // 微信登录code
  }
  ```
- 响应：
  ```json
  {
    "code": 200,
    "data": {
      "token": "string",
      "openid": "string",
      "nickname": "string",
      "avatar": "string"
    }
  }
  ```

#### 2. 文件上传接口

**POST /api/upload/report**
- 功能：上传体检报告
- 请求：multipart/form-data
  - file: 文件（图片或PDF）
- 响应：
  ```json
  {
    "code": 200,
    "data": {
      "file_id": "string",
      "file_url": "string"  // 临时访问URL
    }
  }
  ```

#### 3. OCR识别接口

**POST /api/ocr/recognize**
- 功能：OCR识别体检报告
- 请求参数：
  ```json
  {
    "file_id": "string"
  }
  ```
- 响应：
  ```json
  {
    "code": 200,
    "data": {
      "ocr_result": "string",  // OCR识别的原始文本
      "confidence": 0.95,
      "tables": []  // 表格数据（如果有）
    }
  }
  ```

#### 4. 指标解析接口

**POST /api/parser/parse**
- 功能：解析体检指标
- 请求参数：
  ```json
  {
    "ocr_text": "string"
  }
  ```
- 响应：
  ```json
  {
    "code": 200,
    "data": {
      "indicators": [
        {
          "name": "血红蛋白",
          "value": "120",
          "unit": "g/L",
          "reference_min": "120",
          "reference_max": "160",
          "status": "normal"  // normal, high, low
        }
      ]
    }
  }
  ```

#### 5. AI分析接口

**POST /api/analysis/analyze**
- 功能：AI分析异常指标
- 请求参数：
  ```json
  {
    "indicators": [
      {
        "name": "血红蛋白",
        "value": "110",
        "unit": "g/L",
        "reference_min": "120",
        "reference_max": "160",
        "status": "low"
      }
    ]
  }
  ```
- 响应：
  ```json
  {
    "code": 200,
    "data": {
      "analysis_results": [
        {
          "indicator_name": "血红蛋白",
          "current_value": "110 g/L",
          "reference_range": "120-160 g/L",
          "severity": "轻度偏低",
          "health_impact": "可能导致头晕、乏力等症状",
          "suggestions": [
            "建议增加富含铁的食物摄入，如红肉、动物肝脏",
            "适量补充维生素C有助于铁的吸收",
            "如持续偏低，建议就医检查"
          ]
        }
      ],
      "overall_assessment": "您的体检结果显示轻度贫血，建议注意饮食调理",
      "attention_points": ["血红蛋白偏低"]
    }
  }
  ```

#### 6. 完整分析流程接口

**POST /api/analysis/full-analysis**
- 功能：完整的分析流程（上传 -> OCR -> 解析 -> AI分析）
- 请求：multipart/form-data
  - file: 文件
- 响应：
  ```json
  {
    "code": 200,
    "data": {
      "file_id": "string",
      "ocr_result": {...},
      "indicators": [...],
      "analysis_results": [...],
      "overall_assessment": "string",
      "attention_points": [...]
    }
  }
  ```

## 数据模型

### 前端数据模型

#### 用户信息
```typescript
interface UserInfo {
  openid: string
  nickname: string
  avatar: string
  token: string
  loginTime: number
}
```

#### 体检报告
```typescript
interface HealthReport {
  id: string
  uploadTime: number
  fileName: string
  fileSize: number
  ocrText: string
  indicators: Indicator[]
  analysisResult: AnalysisResult
  thumbnail: string  // 缩略图base64
}
```

#### 指标数据
```typescript
interface Indicator {
  name: string
  value: string
  unit: string
  referenceMin: string
  referenceMax: string
  status: 'normal' | 'high' | 'low'
  category?: string  // 分类：血常规、生化等
}
```

#### 分析结果
```typescript
interface AnalysisResult {
  analysisResults: IndicatorAnalysis[]
  overallAssessment: string
  attentionPoints: string[]
  analysisTime: number
}

interface IndicatorAnalysis {
  indicatorName: string
  currentValue: string
  referenceRange: string
  severity: string
  healthImpact: string
  suggestions: string[]
}
```

### 后端数据模型

#### 请求模型
```python
from pydantic import BaseModel
from typing import List, Optional

class WeChatLoginRequest(BaseModel):
    code: str

class UploadResponse(BaseModel):
    file_id: str
    file_url: str

class OCRRequest(BaseModel):
    file_id: str

class OCRResponse(BaseModel):
    ocr_result: str
    confidence: float
    tables: Optional[List[dict]]

class Indicator(BaseModel):
    name: str
    value: str
    unit: str
    reference_min: str
    reference_max: str
    status: str

class ParseRequest(BaseModel):
    ocr_text: str

class AnalysisRequest(BaseModel):
    indicators: List[Indicator]

class IndicatorAnalysis(BaseModel):
    indicator_name: str
    current_value: str
    reference_range: str
    severity: str
    health_impact: str
    suggestions: List[str]

class AnalysisResponse(BaseModel):
    analysis_results: List[IndicatorAnalysis]
    overall_assessment: str
    attention_points: List[str]
```

## 正确性属性

### 数据一致性
1. 文件上传后必须在30分钟内完成OCR处理，否则自动删除临时文件
2. OCR识别成功率必须达到80%以上，否则提示用户重新上传
3. AI分析结果必须包含所有异常指标的详细说明
4. 本地存储的历史记录必须包含完整的分析结果，确保离线可用

### 业务规则
1. 文件大小限制：10MB
2. 支持的文件格式：JPG, PNG, PDF
3. 单次分析最多处理50个指标
4. 单个用户每天最多上传5次报告（防止滥用）
5. API调用频率限制：每分钟最多30次请求

### 安全约束
1. 所有API请求必须携带有效的token
2. Token有效期：7天
3. 上传的文件在服务器端仅临时存储，处理完成后立即删除
4. 敏感信息（姓名、身份证号）在分享时自动脱敏

## 错误处理

### 前端错误处理

#### 错误类型
```typescript
enum ErrorType {
  NETWORK_ERROR = 'NETWORK_ERROR',
  AUTH_ERROR = 'AUTH_ERROR',
  FILE_ERROR = 'FILE_ERROR',
  OCR_ERROR = 'OCR_ERROR',
  AI_ERROR = 'AI_ERROR',
  STORAGE_ERROR = 'STORAGE_ERROR'
}
```

#### 错误处理策略
1. **网络错误**：显示"网络连接失败，请检查网络设置"，提供重试按钮
2. **认证错误**：清除本地token，跳转到登录页面
3. **文件错误**：显示具体错误信息（如"文件过大"、"格式不支持"）
4. **OCR错误**：提示"识别失败，请重新上传清晰的报告图片"
5. **AI错误**：显示基于规则生成的简要建议，提示"详细分析暂时不可用"
6. **存储错误**：提示"本地存储空间不足"，引导用户清理历史记录

### 后端错误处理

#### HTTP状态码
- 200: 成功
- 400: 请求参数错误
- 401: 未授权
- 403: 禁止访问
- 404: 资源不存在
- 429: 请求过于频繁
- 500: 服务器内部错误
- 503: 服务暂时不可用

#### 错误响应格式
```json
{
  "code": 400,
  "message": "错误描述",
  "detail": "详细错误信息"
}
```

#### 异常处理中间件
```python
from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "code": 400,
            "message": "请求参数验证失败",
            "detail": exc.errors()
        }
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unexpected error: {exc}", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "code": 500,
            "message": "服务器内部错误",
            "detail": str(exc)
        }
    )
```

## 测试策略

### 单元测试

#### 前端单元测试
- 工具：Jest + Vue Test Utils
- 覆盖范围：
  - 工具函数测试（request.ts, storage.ts, crypto.ts）
  - 组件测试（所有可复用组件）
  - Vuex模块测试

#### 后端单元测试
- 工具：pytest + pytest-asyncio
- 覆盖范围：
  - API路由测试
  - 服务层测试
  - 数据模型验证测试

### 集成测试

#### API集成测试
- 工具：pytest + httpx
- 测试场景：
  - 完整的分析流程测试
  - 错误处理测试
  - 认证授权测试

#### 第三方服务集成测试
- 百度OCR API调用测试
- 文心一言API调用测试
- Mock测试（避免消耗免费额度）

### 性能测试

#### 负载测试
- 工具：Locust
- 测试指标：
  - 并发用户数：100
  - 平均响应时间 < 3秒
  - 错误率 < 1%

#### 压力测试
- 测试场景：
  - 文件上传压力测试
  - OCR识别压力测试
  - AI分析压力测试

### 用户验收测试

#### 测试场景
1. **正常流程测试**
   - 上传清晰的体检报告图片
   - 验证OCR识别准确性
   - 验证异常指标识别正确性
   - 验证AI分析结果合理性

2. **异常流程测试**
   - 上传模糊图片
   - 上传超大文件
   - 上传不支持的文件格式
   - 网络异常情况

3. **边界测试**
   - 上传边界大小文件（10MB）
   - OCR识别边界情况（低清晰度图片）
   - 大量异常指标（超过10项）

### 测试覆盖率要求

- 单元测试覆盖率：≥ 80%
- 集成测试覆盖率：≥ 70%
- 核心业务逻辑覆盖率：100%

## 开发计划

### 第一周：基础架构搭建
- Day 1-2: 后端项目初始化，FastAPI框架搭建
- Day 3-4: 前端项目初始化，uni-app项目创建
- Day 5-7: 微信登录功能实现

### 第二周：核心功能开发
- Day 1-2: 文件上传功能实现
- Day 3-4: 百度OCR集成和指标解析
- Day 5-7: 文心一言AI分析集成

### 第三周：UI开发和优化
- Day 1-3: 前端页面开发和样式优化
- Day 4-5: 本地存储和历史记录功能
- Day 6-7: 趋势图和提醒功能

### 第四周：测试和上线
- Day 1-3: 单元测试和集成测试
- Day 4-5: 性能优化和Bug修复
- Day 6-7: 微信小程序审核和上线

## 风险评估

### 技术风险
1. **OCR识别准确率不足**
   - 风险等级：高
   - 缓解措施：使用百度OCR高级API，提供手动编辑功能

2. **AI分析质量不稳定**
   - 风险等级：中
   - 缓解措施：建立规则引擎作为备选方案，持续优化提示词

3. **微信小程序审核不通过**
   - 风险等级：中
   - 缓解措施：严格遵守微信小程序开发规范，提前测试

### 业务风险
1. **免费额度不足**
   - 风险等级：高
   - 缓解措施：监控API使用量，建立用量预警机制

2. **用户隐私问题**
   - 风险等级：高
   - 缓解措施：采用本地存储策略，严格隐私政策

### 应对预案
1. 建立服务降级机制：当第三方服务不可用时，提供基础功能
2. 准备多个OCR服务商备选方案
3. 建立用户反馈机制，快速响应问题

## 参考资料

[^1]: uni-app官方文档 - https://uniapp.dcloud.io/
[^2]: FastAPI官方文档 - https://fastapi.tiangolo.com/
[^3]: 百度OCR API文档 - https://cloud.baidu.com/doc/OCR/index.html
[^4]: 文心一言API文档 - https://cloud.baidu.com/doc/WENXINWORKSHOP/index.html
[^5]: 微信小程序开发文档 - https://developers.weixin.qq.com/miniprogram/dev/framework/
