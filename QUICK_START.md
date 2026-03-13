# 🚀 DOC-Tools 快速入门

**5 分钟上手指南**

---

## 1️⃣ 安装（1 分钟）

```bash
cd /home/admin/.openclaw/workspace/doc-tools
pip install -r requirements.txt
```

---

## 2️⃣ 基本使用（2 分钟）

### 方法 1：命令行转换

```bash
# 转换单个文件
python test_docx_convert.py document.docx output.md

# 查看结果
cat output.md
```

### 方法 2：Python API

```python
from app.docx_parser import parse_docx

# 转换
md = parse_docx('document.docx')
print(md)
```

---

## 3️⃣ 高级功能（2 分钟）

### 生成目录

```bash
# 命令行
python test_docx_convert.py document.docx output.md --toc

# Python
from app.docx_parser import parse_docx
md = parse_docx('document.docx', generate_toc=True)
```

### 批量转换

```bash
# 转换整个目录
python batch_convert.py ./docs -o ./output --toc
```

### 使用模板

```python
from app.docx_converter import convert_with_template

# GitHub 风格
md = convert_with_template('document.docx', 'github')

# 文档风格（带目录）
md = convert_with_template('document.docx', 'docs')

# 博客风格
md = convert_with_template('document.docx', 'blog')
```

---

## 📋 常用命令

```bash
# 查看帮助
python batch_convert.py --help

# 批量转换（带目录和图片）
python batch_convert.py ./input -o ./output --toc --images

# 只转换 H1-H2 目录
python batch_convert.py ./input --toc --toc-level 2

# 安静模式
python batch_convert.py ./input -q
```

---

## 🎨 可用模板

| 模板 | 说明 | 适用场景 |
|------|------|----------|
| `default` | 默认 | 通用 |
| `github` | GitHub 风格 | README |
| `docs` | 技术文档 | 文档 |
| `blog` | 博客文章 | 博客 |
| `minimal` | 极简 | 笔记 |

---

## ✅ 测试状态

```
📊 测试结果：33/33 通过 (100%)
✅ 生产就绪：是
```

---

## 📖 更多文档

- **[README.md](README.md)** - 完整说明
- **[EXAMPLES.md](EXAMPLES.md)** - 详细示例
- **[TEST_REPORT.md](TEST_REPORT.md)** - 测试报告

---

**版本：** v0.3.0  
**更新：** 2026-03-05
