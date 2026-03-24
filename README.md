# Xiaohongshu API Backend

后端 API 服务，提供小红书数据访问能力。

## 快速开始

### 1. 获取 Cookie

从已登录的小红书浏览器中导出 Cookie：
- 登录 xiaohongshu.com
- 打开开发者工具 (F12)
- Application → Cookies → 复制 cookie 字符串

### 2. 部署

#### Render (免费)
```bash
# 使用 CLI 部署
render deploy --service xiaohongshu-api
```

或者连接 GitHub 仓库。

#### Railway
```bash
railway init
railway deploy
```

#### Docker 本地运行
```bash
docker build -t xiaohongshu-api .
docker run -p 5000:5000 -e XHS_COOKIE="your_cookie_here" xiaohongshu-api
```

### 3. 环境变量

| 变量 | 描述 | 必需 |
|------|------|------|
| XHS_COOKIE | 小红书登录 Cookie | 是 |
| PORT | 服务端口 (默认 5000) | 否 |

### 4. API 端点

```
GET  /health              - 健康检查
POST /search              - 搜索笔记
GET  /note/<note_id>     - 获取笔记详情
GET  /user/<user_id>     - 获取用户信息
GET  /notes/<note_id>/comments - 获取评论
```

### 5. 示例请求

```bash
# 搜索
curl -X POST http://localhost:5000/search \
  -H "Content-Type: application/json" \
  -d '{"keyword": "美妆", "page_size": 10}'

# 获取笔记
curl http://localhost:5000/note/abc123xyz

# 获取用户
curl http://localhost:5000/user/user456
```

## 与 Apify 集成

在 Apify Actor 中设置环境变量：
- `XHS_API_URL`: 你的后端 API 地址

或者在 Input 中传入：
```json
{
  "mode": "search",
  "keyword": "美妆",
  "apiUrl": "https://your-api.onrender.com"
}
```
