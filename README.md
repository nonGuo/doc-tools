# 文档处理工具合集

基于 Flask 的文档解析与生成工具集。

## 功能

- 📄 **文档解析**: PDF, DOCX, XLSX, TXT 等格式
- 📝 **文档生成**: 支持多种格式输出
- 🔌 **REST API**: 易于集成的 HTTP 接口

## 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 运行服务

```bash
python app.py
```

服务将在 `http://localhost:5000` 启动。

## API 接口

| 接口 | 方法 | 描述 |
|------|------|------|
| `/` | GET | API 首页 |
| `/api/health` | GET | 健康检查 |
| `/api/parse` | POST | 文档解析 |
| `/api/generate` | POST | 文档生成 |

## 项目结构

```
doc-tools/
├── app/              # 应用包
├── docs/             # 文档
├── tests/            # 测试
├── uploads/          # 上传文件 (自动创建)
├── app.py            # 主应用
├── requirements.txt  # 依赖
└── README.md         # 说明文档
```

## 开发中

- PDF 解析
- Word 文档解析
- Excel 解析
- 文档格式转换
- 批量处理

## License

MIT
