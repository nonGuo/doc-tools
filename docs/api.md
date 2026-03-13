# API 接口文档

## 📋 概述

DOC-Tools 提供 RESTful API 接口，支持文档解析和生成功能。

**基础地址：** `http://localhost:5000`

---

## 🔌 接口列表

### 健康检查

#### `GET /api/health`

检查服务状态。

**响应：**
```json
{
  "status": "healthy",
  "service": "doc-tools",
  "version": "1.0.0"
}
```

---

### 文档解析

#### `POST /api/parse`

自动识别文件格式并解析。

**请求：**
- Content-Type: `multipart/form-data`
- 参数：`file` (文件)

**示例：**
```bash
curl -X POST http://localhost:5000/api/parse \
  -F "file=@document.docx"
```

**响应（DOCX）：**
```json
{
  "message": "解析成功",
  "filename": "document.docx",
  "format": "markdown",
  "content": "# 标题\n\n内容..."
}
```

---

#### `POST /api/parse/docx`

解析 DOCX 文件为 Markdown。

**请求：**
- Content-Type: `multipart/form-data`
- 参数：`file` (DOCX 文件)

**示例：**
```bash
curl -X POST http://localhost:5000/api/parse/docx \
  -F "file=@report.docx"
```

**响应：**
```json
{
  "message": "解析成功",
  "filename": "report.docx",
  "format": "markdown",
  "content": "# 报告标题\n\n## 概述\n\n这是报告内容..."
}
```

**错误响应：**
```json
{
  "error": "请上传 .docx 格式文件"
}
```

---

#### `POST /api/parse/xmind`

解析 XMind 文件为 JSON 树状结构。

**请求：**
- Content-Type: `multipart/form-data`
- 参数：`file` (XMind 文件)

**示例：**
```bash
curl -X POST http://localhost:5000/api/parse/xmind \
  -F "file=@mindmap.xmind"
```

**响应：**
```json
{
  "message": "解析成功",
  "filename": "mindmap.xmind",
  "data": {
    "title": "中心主题",
    "children": [...]
  }
}
```

---

### 文档生成

#### `POST /api/generate`

根据数据结构生成文档。

**请求：**
- Content-Type: `application/json`
- 参数：
  - `format`: 输出格式 (`xmind`, `markdown`, etc.)
  - `data`: 数据结构

**示例（生成 XMind）：**
```bash
curl -X POST http://localhost:5000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "format": "xmind",
    "data": {
      "title": "中心主题",
      "children": [
        {"title": "子主题 1"},
        {"title": "子主题 2"}
      ]
    }
  }'
```

**响应：**
```json
{
  "message": "生成成功",
  "filename": "mindmap.xmind",
  "path": "/path/to/output.xmind"
}
```

---

#### `POST /api/generate/xmind`

生成 XMind 文件。

**请求：**
- Content-Type: `application/json`
- 参数：树状结构数据

**示例：**
```bash
curl -X POST http://localhost:5000/api/generate/xmind \
  -H "Content-Type: application/json" \
  -d '{
    "title": "项目计划",
    "children": [
      {
        "title": "第一阶段",
        "children": [
          {"title": "需求分析"},
          {"title": "设计"}
        ]
      },
      {
        "title": "第二阶段",
        "children": [
          {"title": "开发"},
          {"title": "测试"}
        ]
      }
    ]
  }'
```

---

## 📊 状态码

| 状态码 | 说明 |
|--------|------|
| 200 | 成功 |
| 400 | 请求参数错误 |
| 404 | 资源不存在 |
| 500 | 服务器内部错误 |

---

## 🔐 认证

当前版本无需认证。生产环境建议添加 API Key 或 JWT 认证。

---

## 📝 使用示例

### Python

```python
import requests

# 解析 DOCX
with open('document.docx', 'rb') as f:
    response = requests.post(
        'http://localhost:5000/api/parse/docx',
        files={'file': f}
    )
    
    if response.status_code == 200:
        data = response.json()
        print(data['content'])
    else:
        print(f"错误：{response.json()}")
```

### JavaScript

```javascript
// 解析 DOCX
const formData = new FormData();
formData.append('file', fileInput.files[0]);

fetch('http://localhost:5000/api/parse/docx', {
  method: 'POST',
  body: formData
})
.then(response => response.json())
.then(data => {
  console.log(data.content);
})
.catch(error => {
  console.error('错误:', error);
});
```

### cURL

```bash
# 解析 DOCX
curl -X POST http://localhost:5000/api/parse/docx \
  -F "file=@document.docx" \
  | jq '.content'

# 生成 XMind
curl -X POST http://localhost:5000/api/generate/xmind \
  -H "Content-Type: application/json" \
  -d '{"title":"主题","children":[]}'
```

---

## 🐛 错误处理

所有错误返回统一的 JSON 格式：

```json
{
  "error": "错误描述信息"
}
```

常见错误：

| 错误信息 | 原因 | 解决方案 |
|----------|------|----------|
| `请上传 .docx 格式文件` | 文件扩展名不匹配 | 确保文件是 .docx 格式 |
| `请上传 XMind 文件` | 文件扩展名不匹配 | 确保文件是 .xmind 格式 |
| `请上传文件` | 未提供文件参数 | 添加 file 参数 |
| `解析失败：...` | 文件损坏或格式错误 | 检查文件完整性 |

---

## 📞 技术支持

如有问题，请查看项目文档或提交 Issue。
