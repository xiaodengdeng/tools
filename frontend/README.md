# Health Report Analyzer Frontend

体检检查单分析小程序前端

## 技术栈

- uni-app (Vue 3)
- Vuex 4
- 微信小程序

## 项目结构

```
frontend/
├── pages/              # 页面
│   ├── index/         # 首页
│   ├── upload/        # 上传页面
│   ├── analysis/      # 分析结果页面
│   ├── history/       # 历史记录页面
│   ├── detail/        # 详情页面
│   ├── settings/      # 设置页面
│   └── help/          # 帮助页面
├── components/        # 组件
├── store/            # Vuex 状态管理
├── utils/            # 工具函数
├── common/           # 公共样式
├── static/           # 静态资源
├── App.vue           # 应用入口
├── main.js           # 主入口
├── manifest.json     # 应用配置
└── pages.json        # 页面配置
```

## 开发

### 安装依赖

```bash
npm install
```

### 运行开发环境

```bash
npm run dev:mp-weixin
```

### 构建生产版本

```bash
npm run build:mp-weixin
```

## 配置

### 后端 API 地址

修改 `utils/request.js` 中的 `BASE_URL`：

```javascript
const BASE_URL = 'http://localhost:8000'
```

### 微信小程序 AppID

修改 `manifest.json` 中的 `appid`：

```json
{
  "mp-weixin": {
    "appid": "your-app-id"
  }
}
```

## 功能说明

### 核心功能

1. **微信登录** - 自动获取用户信息
2. **上传报告** - 支持图片和PDF格式
3. **OCR识别** - 自动识别体检报告内容
4. **AI分析** - 分析异常指标并给出建议
5. **历史记录** - 保存分析记录，方便对比

### 数据存储

所有数据仅存储在本地设备，保护用户隐私：
- 用户信息：token、openid
- 历史记录：分析结果

## 注意事项

1. 确保后端服务已启动
2. 配置正确的API地址
3. 在微信开发者工具中调试
