# DOC-Tools 快速使用指南

## 🚀 三种使用方式

### 1️⃣ 命令行（最简单）

```bash
# 转换单个文件
python test_docx_convert.py 文档.docx 输出.md

# 查看转换结果
cat 输出.md
```

### 2️⃣ Python API（集成到代码）

```python
from app.docx_parser import parse_docx, parse_docx_to_file

# 方式 A：获取 Markdown 字符串
md = parse_docx('文档.docx')
print(md)

# 方式 B：直接保存为文件
parse_docx_to_file('文档.docx', '输出.md')

# 方式 C：提取图片
parse_docx_to_file('文档.docx', '输出.md', extract_images=True)
```

### 3️⃣ REST API（Web 服务）

```bash
# 启动服务
python app.py

# 调用 API
curl -X POST http://localhost:5000/api/parse/docx \
  -F "file=@文档.docx"
```

---

## 📋 支持的功能

| 功能 | 状态 |
|------|------|
| 标题 (H1-H6) | ✅ |
| 段落 | ✅ |
| 粗体/斜体 | ✅ |
| 表格 | ✅ |
| 列表（有序/无序） | ✅ |
| 超链接 | ✅ |
| 图片提取 | ✅ |
| 目录生成 | 🚧 第三阶段 |
| 批量处理 | 🚧 第三阶段 |

---

## 📁 项目结构

```
doc-tools/
├── app.py                    # Flask 主程序
├── app/
│   ├── docx_parser.py        # DOCX 解析器 ⭐
│   ├── xmind_parser.py       # XMind 解析器
│   └── xmind_generator.py    # XMind 生成器
├── docs/                     # 文档
├── tests/                    # 测试
├── quick_test.py             # 第一阶段测试
├── quick_test_stage2.py      # 第二阶段测试
└── requirements.txt          # 依赖
```

---

## 🔗 详细文档

- **使用指南**: `docs/docx-to-markdown.md`
- **API 文档**: `docs/api.md`
- **开发进度**: `STAGE2_COMPLETE.md`
- **项目说明**: `README.md`

---

## 💡 示例

### 转换带表格的文档

```python
from app.docx_parser import DocxParser

parser = DocxParser('报告.docx')
markdown = parser.parse()

# markdown 内容包含：
# # 标题
# 
# | 列 1 | 列 2 |
# |------|------|
# | 数据 | 数据 |
# 
# - 列表项
# 1. 有序项
```

### 批量转换

```python
import glob
from app.docx_parser import parse_docx_to_file

for docx_file in glob.glob('*.docx'):
    md_file = docx_file.replace('.docx', '.md')
    parse_docx_to_file(docx_file, md_file)
    print(f"✅ {docx_file} → {md_file}")
```

---

## ⚠️ 注意事项

1. 确保已安装依赖：`pip install -r requirements.txt`
2. 图片提取需要设置 `extract_images=True`
3. 复杂格式（文本框、艺术字）可能无法完美转换
4. 输出文件使用 UTF-8 编码

---

**版本：** v0.2.0  
**更新：** 2026-03-05
